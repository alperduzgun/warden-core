"""
AST-based sensitive data in logs detection check.

Only flags when a sensitive variable is passed as an argument,
NOT when the word appears inside a message string.
"""

from __future__ import annotations

import ast
from typing import Any

from warden.shared.infrastructure.logging import get_logger
from warden.validation.domain.check import (
    CheckContext,
    CheckFinding,
    CheckResult,
    CheckSeverity,
    ValidationCheck,
)
from warden.validation.domain.frame import CodeFile

logger = get_logger(__name__)

_SENSITIVE_NAMES = {
    "password", "passwd", "pwd", "secret", "api_key", "apikey", "token",
    "auth_token", "access_token", "refresh_token", "private_key", "credential",
}
_LOG_FUNCS = {"logging.debug", "logging.info", "logging.warning", "logging.error",
               "logging.critical", "logging.exception", "logger.debug", "logger.info",
               "logger.warning", "logger.error", "logger.critical", "logger.exception",
               "logger.warn", "print"}


class SensitiveLoggingASTCheck(ValidationCheck):
    """Detects sensitive variables logged in plaintext using AST."""

    id = "sensitive-logging-ast"
    name = "Sensitive Data in Logs (AST)"
    description = "AST-based detection of sensitive data in log calls"
    severity = CheckSeverity.MEDIUM
    version = "1.0.0"
    author = "Warden Security Team"
    enabled_by_default = False

    async def execute_async(self, code_file: CodeFile, context: CheckContext | None = None) -> CheckResult:
        findings: list[CheckFinding] = []
        try:
            tree = ast.parse(code_file.content)
        except SyntaxError:
            return CheckResult(check_id=self.id, check_name=self.name, passed=True, findings=[])

        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            func_name = self._func_name(node.func)
            if func_name not in _LOG_FUNCS:
                continue

            # Check positional / keyword arguments
            for arg in node.args + [kw.value for kw in node.keywords]:
                # Bare variable name
                if isinstance(arg, ast.Name) and arg.id.lower() in _SENSITIVE_NAMES:
                    findings.append(self._finding(code_file, node, arg.id))
                # f-string interpolation: f"...{token}..."
                elif isinstance(arg, ast.JoinedStr):
                    for val in arg.values:
                        if isinstance(val, ast.FormattedValue):
                            inner = val.value
                            if isinstance(inner, ast.Name) and inner.id.lower() in _SENSITIVE_NAMES:
                                findings.append(self._finding(code_file, node, inner.id))

        return CheckResult(check_id=self.id, check_name=self.name, passed=len(findings) == 0, findings=findings)

    def _func_name(self, node: ast.expr) -> str:
        parts: list[str] = []
        current: ast.expr = node
        while isinstance(current, ast.Attribute):
            parts.append(current.attr)
            current = current.value
        if isinstance(current, ast.Name):
            parts.append(current.id)
        parts.reverse()
        return ".".join(parts)

    def _finding(self, code_file: CodeFile, node: ast.Call, var_name: str) -> CheckFinding:
        return CheckFinding(
            check_id=self.id,
            check_name=self.name,
            severity=self.severity,
            message=f"Sensitive variable '{var_name}' logged in plaintext",
            location=f"{code_file.path}:{getattr(node, 'lineno', 0)}",
            code_snippet=ast.get_source_segment(code_file.content, node),
            suggestion="Mask or redact sensitive values before logging.",
            pattern_confidence=0.90,
        )
