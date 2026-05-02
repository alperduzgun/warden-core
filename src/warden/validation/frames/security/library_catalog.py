"""
Library Semantics Catalog.

Loads structured safety contracts for popular libraries from YAML
and exposes query methods for checks and the taint engine.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import yaml

from warden.shared.infrastructure.logging import get_logger

logger = get_logger(__name__)


class LibraryCatalog:
    """
    Structured library-semantics catalog.

    Provides:
      - is_safe_sink(func_name)      → bool
      - is_aliased_builtin(func_name) → str | None
      - is_orm_safe(module, method)   → bool
    """

    _instance: LibraryCatalog | None = None

    def __init__(self, data: dict[str, Any]) -> None:
        self._safe_sinks: set[str] = set()
        self._safe_sink_prefixes: set[str] = set()
        self._aliased_builtins: dict[str, str] = {}
        self._orm_safe: dict[str, set[str]] = {}

        for entry in data.get("safe_sinks", []):
            method = entry.get("method", "")
            if method:
                self._safe_sinks.add(method)
                # Also store prefix for partial matching (e.g. "asyncpg.execute" matches "pool.execute" if pool is asyncpg)
                parts = method.split(".")
                if len(parts) >= 2:
                    self._safe_sink_prefixes.add(parts[-1])

        for entry in data.get("aliased_builtins", []):
            method = entry.get("method", "")
            alias = entry.get("alias_for", "")
            if method and alias:
                self._aliased_builtins[method] = alias

        for entry in data.get("orm_safe", []):
            module = entry.get("module", "")
            methods = entry.get("methods", [])
            if module and methods:
                self._orm_safe[module] = set(methods)

    @classmethod
    def load(cls, project_root: Path | None = None) -> LibraryCatalog:
        """Load catalog from bundled YAML (and optionally project override)."""
        if cls._instance is not None:
            return cls._instance

        catalog_path = Path(__file__).with_suffix(".yaml")
        data: dict[str, Any] = {"safe_sinks": [], "aliased_builtins": [], "orm_safe": []}

        if catalog_path.exists():
            try:
                with open(catalog_path, encoding="utf-8") as fh:
                    loaded = yaml.safe_load(fh)
                    if isinstance(loaded, dict):
                        data = loaded
            except Exception as exc:
                logger.warning("library_catalog_load_failed", path=str(catalog_path), error=str(exc))

        # TODO: load project-specific override from .warden/library_catalog.yaml
        cls._instance = cls(data)
        return cls._instance

    @classmethod
    def reset(cls) -> None:
        """Drop cached instance (useful in tests)."""
        cls._instance = None

    def is_safe_sink(self, func_name: str) -> bool:
        """Return True when *func_name* is a known parameterized-query sink."""
        if not func_name:
            return False
        if func_name in self._safe_sinks:
            return True
        # Suffix match: "pool.execute" → ends with "execute" and is in safe list
        for sink in self._safe_sinks:
            if func_name.endswith(sink.split(".")[-1]):
                # Additional heuristic: if the func_name contains the library name
                lib = sink.split(".")[0]
                if lib in func_name.lower():
                    return True
        return False

    def is_aliased_builtin(self, func_name: str) -> str | None:
        """
        Return the alias target if *func_name* is a library method that shares
        a name with a Python builtin but has different semantics.
        Examples: ``redis.Redis.eval`` → ``"lua-script"``.
        """
        if not func_name:
            return None
        if func_name in self._aliased_builtins:
            return self._aliased_builtins[func_name]
        # Suffix match ONLY for attribute calls (contains dot) — never match bare names
        if "." not in func_name:
            return None
        suffix = func_name.split(".")[-1]
        for full_name, alias in self._aliased_builtins.items():
            if full_name.endswith(f".{suffix}"):
                return alias
        return None

    def is_orm_safe(self, module: str, method: str) -> bool:
        """Return True when *module.method* is a known ORM safe method."""
        if module in self._orm_safe:
            return method in self._orm_safe[module]
        return False

    def has_safe_sink_in_text(self, text: str) -> bool:
        """
        Heuristic for regex-based checks: return True if *text* contains a call
        to a known parameterized-query safe sink (e.g. asyncpg.fetch) AND there
        is evidence of parameterization (second arg, *params, or $1 placeholder).
        """
        if not text:
            return False
        text_lower = text.lower()
        for sink in self._safe_sinks:
            sink_name = sink.split(".")[-1]
            if not re.search(rf"\b{re.escape(sink_name)}\s*\(", text_lower):
                continue
            # Evidence of parameterization (second arg is *params, a list/dict literal, or a bare word)
            if re.search(rf"\b{re.escape(sink_name)}\s*\(\s*\w+\s*,\s*", text_lower):
                return True
            if re.search(r"\$[1-9]\b", text_lower):
                return True
            if re.search(r"\bparams\s*=" , text_lower):
                return True
        return False
