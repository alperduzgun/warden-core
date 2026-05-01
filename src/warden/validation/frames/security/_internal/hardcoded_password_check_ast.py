"""
AST-based hardcoded password detection check.

Distinguishes assignments (password = "admin") from comparisons (scope != "admin").
"""

from __future__ import annotations

import ast
import re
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

_PASSWORD_KEYWORDS = {"password", "passwd", "pwd", "secret", "token", "api_key", "apikey"}
_WEAK_PASSWORDS = {"password", "admin", "root", "123456", "12345678", "qwerty", "abc123", "letmein", "monkey", "admin123"}


class HardcodedPasswordASTCheck(ValidationCheck):
    """Detects hardcoded passwords using AST context."""

    id = "hardcoded-password-ast"
    name = "Hardcoded Password Detection (AST)"
    description = "AST-based detection of hardcoded passwords"
    severity = CheckSeverity.HIGH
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
            # Assignment context: password = "admin"
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    name = self._name_from(target)
                    if name and any(kw in name.lower() for kw in _PASSWORD_KEYWORDS):
                        value = self._string_value(node.value)
                        if value and len(value) >= 3:
                            findings.append(
                                CheckFinding(
                                    check_id=self.id,
                                    check_name=self.name,
                                    severity=self.severity,
                                    message=f"Hardcoded {name} detected",
                                    location=f"{code_file.path}:{getattr(node, 'lineno', 0)}",
                                    code_snippet=ast.get_source_segment(code_file.content, node),
                                    suggestion="Use environment variables or a secrets manager.",
                                    pattern_confidence=0.92,
                                )
                            )
            # Comparison context: scope != "admin" — skip entirely
            elif isinstance(node, ast.Compare):
                # Do not flag comparisons; only assignments are dangerous
                continue
            # Weak password literal anywhere in an assignment
            elif isinstance(node, ast.Constant) and isinstance(node.value, str):
                val_lower = node.value.lower()
                if val_lower in _WEAK_PASSWORDS:
                    # Only flag if parent is an Assign (not Compare)
                    parent = self._find_parent(tree, node)
                    if isinstance(parent, ast.Assign):
                        findings.append(
                            CheckFinding(
                                check_id=self.id,
                                check_name=self.name,
                                severity=CheckSeverity.HIGH,
                                message=f"Common weak password detected: '{node.value}'",
                                location=f"{code_file.path}:{getattr(node, 'lineno', 0)}",
                                code_snippet=ast.get_source_segment(code_file.content, node),
                                suggestion="Use a strong, unique password.",
                                pattern_confidence=0.75,
                            )
                        )

        return CheckResult(check_id=self.id, check_name=self.name, passed=len(findings) == 0, findings=findings)

    def _name_from(self, node: ast.expr) -> str | None:
        if isinstance(node, ast.Name):
            return node.id
        if isinstance(node, ast.Attribute):
            return node.attr
        return None

    def _string_value(self, node: ast.expr) -> str | None:
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return node.value
        return None

    def _find_parent(self, tree: ast.AST, target: ast.AST) -> ast.AST | None:
        for node in ast.walk(tree):
            for child in ast.iter_child_nodes(node):
                if child is target:
                    return node
        return None
