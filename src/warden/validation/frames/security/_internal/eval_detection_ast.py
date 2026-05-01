"""
AST-based eval() detection check.

Distinguishes builtin eval() from library methods like redis.eval().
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


class EvalDetectionASTCheck(ValidationCheck):
    """Detects dangerous eval() calls using AST resolution."""

    id = "eval-detection-ast"
    name = "Eval Detection (AST)"
    description = "AST-based detection of dangerous eval() calls"
    severity = CheckSeverity.CRITICAL
    version = "1.0.0"
    author = "Warden Security Team"
    enabled_by_default = False  # Behind feature flag

    async def execute_async(self, code_file: CodeFile, context: CheckContext | None = None) -> CheckResult:
        findings: list[CheckFinding] = []
        try:
            tree = ast.parse(code_file.content)
        except SyntaxError:
            return CheckResult(check_id=self.id, check_name=self.name, passed=True, findings=[])

        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            func = node.func
            # Bare eval() — dangerous
            if isinstance(func, ast.Name) and func.id == "eval":
                findings.append(
                    CheckFinding(
                        check_id=self.id,
                        check_name=self.name,
                        severity=self.severity,
                        message="Dangerous eval() call detected",
                        location=f"{code_file.path}:{getattr(node, 'lineno', 0)}",
                        code_snippet=ast.get_source_segment(code_file.content, node),
                        suggestion="Use ast.literal_eval() for safe literal evaluation.",
                        pattern_confidence=0.95,
                    )
                )
            # builtins.eval — also dangerous
            elif isinstance(func, ast.Attribute) and func.attr == "eval":
                chain = self._attr_chain(func)
                if chain and chain[0] == "builtins":
                    findings.append(
                        CheckFinding(
                            check_id=self.id,
                            check_name=self.name,
                            severity=self.severity,
                            message="Dangerous builtins.eval() call detected",
                            location=f"{code_file.path}:{getattr(node, 'lineno', 0)}",
                            code_snippet=ast.get_source_segment(code_file.content, node),
                            suggestion="Use ast.literal_eval() for safe literal evaluation.",
                            pattern_confidence=0.95,
                        )
                    )
                # Anything else (redis.eval, self._client.eval) is safe → skip

        return CheckResult(check_id=self.id, check_name=self.name, passed=len(findings) == 0, findings=findings)

    def _attr_chain(self, node: ast.expr) -> list[str]:
        """Resolve an Attribute chain into a list of names."""
        parts: list[str] = []
        current: ast.expr = node
        while isinstance(current, ast.Attribute):
            parts.append(current.attr)
            current = current.value
        if isinstance(current, ast.Name):
            parts.append(current.id)
        parts.reverse()
        return parts
