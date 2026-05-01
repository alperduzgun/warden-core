"""
AST-based SQL injection detection check.

Identifies the wrapping Call expression to determine if the query
is passed with parameters (safe) or without (dangerous).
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

_SQL_KEYWORDS = {"select", "insert", "update", "delete", "drop", "create", "alter"}
_SAFE_SINKS = {"execute", "fetch", "fetchrow", "fetchval", "executemany"}


class SQLInjectionASTCheck(ValidationCheck):
    """Detects SQL injection using AST call-site analysis."""

    id = "sql-injection-ast"
    name = "SQL Injection Detection (AST)"
    description = "AST-based detection of SQL injection vulnerabilities"
    severity = CheckSeverity.CRITICAL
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
            sink_name = func_name.split(".")[-1]
            if sink_name not in _SAFE_SINKS:
                continue

            # Arg 0 is the SQL query
            if not node.args:
                continue
            query_arg = node.args[0]

            # Check if arg 0 is an f-string or concatenation containing SQL keywords
            if not self._is_dynamic_sql(query_arg):
                continue

            # Safe if there is a second argument (parameters)
            if len(node.args) >= 2 or any(kw.arg for kw in node.keywords):
                continue

            findings.append(
                CheckFinding(
                    check_id=self.id,
                    check_name=self.name,
                    severity=self.severity,
                    message="Potential SQL injection: dynamic query without parameters",
                    location=f"{code_file.path}:{getattr(node, 'lineno', 0)}",
                    code_snippet=ast.get_source_segment(code_file.content, node),
                    suggestion="Use parameterized queries: cursor.execute(sql, params)",
                    pattern_confidence=0.92,
                )
            )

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

    def _is_dynamic_sql(self, node: ast.expr) -> bool:
        """Return True if node is an f-string or concatenation containing SQL keywords."""
        if isinstance(node, ast.JoinedStr):
            return self._contains_sql_keyword(node)
        if isinstance(node, ast.BinOp):
            return self._contains_sql_keyword(node)
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return any(kw in node.value.lower() for kw in _SQL_KEYWORDS)
        return False

    def _contains_sql_keyword(self, node: ast.AST) -> bool:
        """Recursively check if any string literal in the node contains SQL keywords."""
        for child in ast.walk(node):
            if isinstance(child, ast.Constant) and isinstance(child.value, str):
                if any(kw in child.value.lower() for kw in _SQL_KEYWORDS):
                    return True
        return False
