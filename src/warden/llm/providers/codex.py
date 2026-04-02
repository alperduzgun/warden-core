"""
Codex LLM Client (Local CLI)

Wraps the `codex exec` subcommand for non-interactive, read-only analysis.
Mirrors the ClaudeCodeClient pattern: subprocess → parse response → LlmResponse.

Design:
- `--sandbox read-only` prevents any file modification during scan
- `--output-last-message` captures the final agent response cleanly
- Falls back to stdout when output file is unavailable
"""

from __future__ import annotations

import asyncio
import os
import re
import shutil
import tempfile
import time
from pathlib import Path

import structlog

from ..registry import ProviderRegistry
from ..types import LlmProvider, LlmRequest, LlmResponse
from .base import ILlmClient, detect_provider_error
from ._cli_subprocess import run_cli_subprocess

logger = structlog.get_logger(__name__)

DEFAULT_TIMEOUT_SECONDS = 120
MAX_PROMPT_LENGTH = 100_000

# Matches "[timestamp] Assistant response:" anywhere in text
# Models that are NOT native to Codex CLI — injected by OrchestratedLlmClient
_EXTERNAL_MODEL_PREFIXES = ("claude-", "gpt-", "qwen", "llama", "gemma", "mistral", "deepseek")


def _is_external_model(model: str) -> bool:
    """Return True if model name was injected by orchestrator, not user-configured for Codex."""
    lower = model.lower()
    return any(lower.startswith(p) for p in _EXTERNAL_MODEL_PREFIXES)


_ASSISTANT_RESPONSE_RE = re.compile(
    r"\[[\d\-T:]+\]\s+Assistant\s+response:\s*\n",
)


def _strip_codex_banner(text: str) -> str:
    """Extract the assistant response from Codex CLI output.

    Codex CLI stdout contains a full transcript:
        [ts] OpenAI Codex v0.27.0 ...
        --------
        workdir: /path
        ...
        --------
        [ts] User instructions:
        <prompt>
        --------
        [ts] Assistant response:
        <actual content>       <-- we want this

    Newer versions prepend a reasoning config block before the transcript:
        reasoning effort: medium
        reasoning summaries: auto
        --------
        [ts] User instructions: ...

    The --output-last-message file may contain clean content or
    the same transcript format. This function handles both.
    """
    # Pre-step: Strip "reasoning effort/summaries:" preamble from newer Codex versions.
    # These lines appear before the main transcript and confuse the banner detector.
    text = re.sub(
        r"^(?:reasoning\s+\w+(?:\s+\w+)?:[^\n]*\n)+-{4,}[^\n]*\n",
        "",
        text,
    ).strip()

    # Strategy 1: Find the last "Assistant response:" marker
    matches = list(_ASSISTANT_RESPONSE_RE.finditer(text))
    if matches:
        last_match = matches[-1]
        return text[last_match.end() :].strip()

    # Strategy 2: If no assistant marker, text might be clean already
    # or have just the stdout banner (no transcript blocks).
    # Strip: [ts] OpenAI Codex ...\n--------\nkey: val\n...
    cleaned = re.sub(
        r"^\[[\d\-T:]+\]\s+OpenAI Codex[^\n]*\n(?:-{4,}[^\n]*\n)?(?:\w+:[^\n]*\n)*\n*",
        "",
        text,
        count=1,
    ).strip()
    return cleaned if cleaned else text


class CodexClient(ILlmClient):
    def __init__(self, endpoint: str | None = None, default_model: str | None = None) -> None:
        self._endpoint = endpoint or "cli"
        # "codex-local" is a placeholder; omit -m flag so codex uses its own config
        self._default_model = default_model or "codex-local"
        self._timeout = DEFAULT_TIMEOUT_SECONDS
        self._cli_path = shutil.which("codex") or "codex"

    @property
    def provider(self) -> LlmProvider:
        return LlmProvider.CODEX

    async def is_available_async(self) -> bool:
        try:
            return shutil.which("codex") is not None
        except Exception:
            return False

    async def send_async(self, request: LlmRequest) -> LlmResponse:
        start_time = time.perf_counter()
        model = request.model or self._default_model

        if not await self.is_available_async():
            return self._error_response("Codex CLI not found on PATH.", model, 0)

        full_prompt = request.user_message or ""
        if request.system_prompt:
            full_prompt = f"{request.system_prompt}\n\n{full_prompt}"

        if not full_prompt:
            return self._error_response("Empty prompt", model, 0)

        if len(full_prompt) > MAX_PROMPT_LENGTH:
            return self._error_response(f"Prompt too large: {len(full_prompt)} > {MAX_PROMPT_LENGTH}", model, 0)

        # Write response to a temp file to capture cleanly
        fd, output_file = tempfile.mkstemp(suffix=".txt", prefix="warden_codex_")
        os.close(fd)
        timeout = max(request.timeout_seconds or 0, self._timeout)

        try:
            cmd = [
                self._cli_path,
                "exec",
                "--sandbox",
                "read-only",
                "--color",
                "never",
                "--skip-git-repo-check",
                "--output-last-message",
                output_file,
            ]
            # Only pass -m when user explicitly configured a Codex-compatible model.
            # Ignore models injected by OrchestratedLlmClient (e.g. "claude-sonnet-4-*",
            # "qwen2.5-*") — Codex manages its own model via ~/.codex/config.toml.
            if model and model != "codex-local" and not _is_external_model(model):
                cmd.extend(["-m", model])
            # "--" terminates option parsing so a prompt starting with "--" is safe
            cmd.extend(["--", full_prompt])

            stdout_text, stderr_text, returncode = await run_cli_subprocess(
                cmd, timeout=float(timeout)
            )

            duration_ms = self._calc_duration_ms(start_time)

            if returncode != 0:
                # codex writes all output (including errors) to stdout, not stderr.
                # Extract ERROR lines from stdout for a clean message; fall back to
                # last 400 chars of stdout or stderr if no ERROR lines found.
                raw_error = stdout_text.strip() or stderr_text.strip()
                error_lines = [l for l in raw_error.splitlines() if l.startswith("ERROR:")]
                error = "\n".join(error_lines) if error_lines else raw_error[-400:]
                logger.error("codex_exec_failed", returncode=returncode, error=error[:400])
                return self._error_response(
                    f"codex exec failed (exit {returncode}): {error}", model, duration_ms
                )

            # Prefer the dedicated output file; fall back to stdout
            content = ""
            try:
                raw_file = Path(output_file).read_text(encoding="utf-8").strip()
                if raw_file:
                    content = raw_file
                    logger.debug("codex_output_source", source="file", length=len(content))
            except Exception:
                pass
            if not content:
                raw_stdout = stdout_text.strip()
                if raw_stdout:
                    content = raw_stdout
                    logger.debug("codex_output_source", source="stdout", length=len(content))

            # Strip Codex CLI banner / transcript wrapper from response
            content = _strip_codex_banner(content)

            # Detect rate limit / provider errors hidden in successful output
            rate_limit_msg = detect_provider_error(content)
            if rate_limit_msg:
                logger.error("codex_rate_limit_detected", message=rate_limit_msg)
                return self._error_response(f"Provider rate limit: {rate_limit_msg}", model, duration_ms)

            if not content:
                return self._error_response("Empty response from codex", model, duration_ms)

            logger.info("codex_success", duration_ms=duration_ms, response_length=len(content))
            return LlmResponse(
                content=content,
                success=True,
                provider=self.provider,
                model=model,
                duration_ms=duration_ms,
            )

        except (asyncio.TimeoutError, TimeoutError):
            duration_ms = self._calc_duration_ms(start_time)
            logger.error("codex_timeout", timeout=timeout)
            return self._error_response(f"Timeout after {timeout}s", model, duration_ms)
        except asyncio.CancelledError:
            raise
        except Exception as e:
            duration_ms = self._calc_duration_ms(start_time)
            logger.warning("codex_error", error=str(e))
            return self._error_response(str(e), model, duration_ms)
        finally:
            try:
                os.unlink(output_file)
            except Exception:
                pass

    def _error_response(self, message: str, model: str, duration_ms: int = 0) -> LlmResponse:
        return LlmResponse(
            content="",
            success=False,
            error_message=message,
            provider=self.provider,
            model=model,
            duration_ms=duration_ms,
        )

    @staticmethod
    def _calc_duration_ms(start_time: float) -> int:
        return int((time.perf_counter() - start_time) * 1000)


def _factory(config) -> ILlmClient:
    return CodexClient(endpoint=config.endpoint, default_model=config.default_model)


# Self-register
ProviderRegistry.register(LlmProvider.CODEX, _factory)
