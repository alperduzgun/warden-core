"""
Hardcoded Password Detection Check.

Detects hardcoded passwords in code:
- Variable assignments with "password" in name
- Configuration files with passwords
- Authentication code with hardcoded credentials
"""

import re
from typing import Any

from warden.shared.infrastructure.logging import get_logger
from warden.validation.domain.check import (
    CheckFinding,
    CheckResult,
    CheckSeverity,
    ValidationCheck,
    CheckContext,
)
from warden.validation.domain.fp_exclusions import get_fp_exclusion_registry
from warden.validation.domain.frame import CodeFile

logger = get_logger(__name__)


class HardcodedPasswordCheck(ValidationCheck):
    """
    Detects hardcoded passwords in code.

    Patterns detected:
    - password = "secret"
    - PASSWORD = "admin123"
    - pwd = "12345"
    - auth_token = "hardcoded_token"

    Severity: CRITICAL (credential exposure)
    """

    id = "hardcoded-password"
    name = "Hardcoded Password Detection"
    description = "Detects hardcoded passwords and authentication credentials"
    severity = CheckSeverity.CRITICAL
    version = "1.0.0"
    author = "Warden Security Team"
    enabled_by_default = True

    # Password-related variable names
    PASSWORD_KEYWORDS = [
        "password",
        "passwd",
        "pwd",
        "pass",
        "secret",
        "auth",
        "credential",
        "token",
        "key",
    ]

    # Weak/common passwords (for detection)
    COMMON_PASSWORDS = [
        "password",
        "admin",
        "root",
        "123456",
        "12345678",
        "qwerty",
        "abc123",
        "letmein",
        "monkey",
        "admin123",
    ]

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        """Initialize hardcoded password check."""
        super().__init__(config)

        # Load custom keywords
        custom_keywords = self.config.get("custom_keywords", [])
        self.keywords = self.PASSWORD_KEYWORDS + custom_keywords

        # Build and pre-compile patterns (KISS optimization)
        self.patterns = self._build_patterns()
        self._compiled_patterns = [
            (re.compile(pattern_str, re.IGNORECASE), description) for pattern_str, description in self.patterns
        ]

        # Pre-compile safe patterns
        self._safe_patterns = [
            re.compile(r"os\.getenv\("),
            re.compile(r"os\.environ\["),
            re.compile(r"process\.env\."),
            re.compile(r"System\.getenv\("),
            re.compile(r"Environment\.GetEnvironmentVariable\("),
            re.compile(r"input\("),  # User input (not hardcoded)
            re.compile(r"getpass\("),  # Password prompt
        ]

        self._fp_registry = get_fp_exclusion_registry()

        # Pre-compile weak password patterns
        self._compiled_weak_patterns = [
            (re.compile(rf'["\']({weak_password})["\']', re.IGNORECASE), weak_password)
            for weak_password in self.COMMON_PASSWORDS
        ]

    def _build_patterns(self) -> list[tuple[str, str]]:
        """Build regex patterns for password detection."""
        patterns = []

        for keyword in self.keywords:
            # Pattern: keyword = "value" (with various quotes)
            patterns.append(
                (
                    rf'\b{keyword}\s*=\s*["\'][^"\'{{}}]+["\']',
                    f"Hardcoded {keyword} detected",
                )
            )

            # Pattern: keyword: "value" (YAML/JSON style)
            patterns.append(
                (
                    rf'\b{keyword}\s*:\s*["\'][^"\'{{}}]+["\']',
                    f"Hardcoded {keyword} in config",
                )
            )

        return patterns

    async def execute_async(self, code_file: CodeFile, context: CheckContext | None = None) -> CheckResult:
        """Execute hardcoded password detection."""
        findings: list[CheckFinding] = []
        lines = code_file.content.split("\n")
        in_docstring = False
        is_test = getattr(context, "is_test_file", False) if context else False

        for line_num, line in enumerate(lines, start=1):
            stripped = line.strip()

            # Track docstring boundaries
            docstring_toggles = stripped.count('"""') + stripped.count("'''")
            if docstring_toggles % 2 == 1:
                in_docstring = not in_docstring
            if in_docstring or docstring_toggles >= 2:
                continue

            # Skip comment-only lines
            if stripped.startswith("#") or stripped.startswith("//"):
                continue

            # Skip if using environment variables (safe)
            if self._is_safe_pattern(line):
                continue

            # Check each pre-compiled pattern
            for compiled_pattern, description in self._compiled_patterns:
                match = compiled_pattern.search(line)

                if match and self._is_likely_password(match.group(0)):
                    # FP exclusion (path-based: scanner impl files contain pattern strings)
                    exclusion = self._fp_registry.check(
                        check_id=self.id,
                        matched_line=line,
                        context_lines=[],
                        file_path=str(code_file.path),
                    )
                    if exclusion.is_excluded:
                        break

                    # Check if suppressed via inline comment
                    suppression_matcher = self._get_suppression_matcher(code_file.path)
                    if suppression_matcher and suppression_matcher.is_suppressed(
                        line=line_num,
                        rule=self.id,
                        file_path=str(code_file.path),
                        code=code_file.content,
                    ):
                        logger.debug(
                            "finding_suppressed_inline",
                            line=line_num,
                            rule=self.id,
                            file=code_file.path,
                        )
                        break  # Skip this finding

                    findings.append(
                        CheckFinding(
                            check_id=self.id,
                            check_name=self.name,
                            severity=self.severity,
                            message=description,
                            location=f"{code_file.path}:{line_num}",
                            code_snippet=self._mask_password(line.strip()),
                            suggestion=(
                                "Use environment variables or secret management:\n"
                                "✅ GOOD: password = os.getenv('DB_PASSWORD')\n"
                                "✅ GOOD: Use Azure Key Vault, AWS Secrets Manager\n"
                                "❌ BAD: password = 'hardcoded_secret'"  # warden-ignore
                            ),
                            documentation_url="https://cwe.mitre.org/data/definitions/798.html",
                            # High confidence: check already filters env vars, comments, docstrings
                            pattern_confidence=0.20 if is_test else 0.88,
                        )
                    )
                    break  # Only report once per line

        # Check for common weak passwords
        findings.extend(self._check_weak_passwords(code_file, is_test))

        return CheckResult(
            check_id=self.id,
            check_name=self.name,
            passed=len(findings) == 0,
            findings=findings,
        )

    def _is_safe_pattern(self, line: str) -> bool:
        """Check if line uses safe patterns (env vars, etc.)."""
        return any(compiled.search(line) for compiled in self._safe_patterns)

    def _is_likely_password(self, matched_text: str) -> bool:
        """
        Heuristic to determine if matched text is likely a password.

        Excludes:
        - Empty strings
        - Placeholder values (e.g., "your_password_here")
        - Short values (< 3 chars)
        """
        # Extract the value part
        value_match = re.search(r'["\']([^"\']+)["\']', matched_text)
        if not value_match:
            return False

        value = value_match.group(1).lower()

        # Exclude placeholders
        placeholders = [
            "your_password",
            "password_here",
            "enter_password",
            "change_me",
            "placeholder",
            "example",
            "todo",
            "xxx",
        ]

        if any(placeholder in value for placeholder in placeholders):
            return False

        # Exclude empty or very short values
        if len(value) < 3:
            return False

        # Exclude template variables
        return not ("{{" in value or "}}" in value or "${" in value)

    def _check_weak_passwords(self, code_file: CodeFile, is_test: bool = False) -> list[CheckFinding]:
        """Check for common weak passwords."""
        findings: list[CheckFinding] = []
        in_docstring = False

        for line_num, line in enumerate(code_file.content.split("\n"), start=1):
            stripped = line.strip()

            # Track docstring boundaries
            docstring_toggles = stripped.count('"""') + stripped.count("'''")
            if docstring_toggles % 2 == 1:
                in_docstring = not in_docstring
            if in_docstring or docstring_toggles >= 2:
                continue

            # Skip comment-only lines
            if stripped.startswith("#") or stripped.startswith("//"):
                continue

            # Skip collection items: lines composed entirely of quoted strings
            # separated by commas (frozenset/list/set/tuple definitions, blocklists, etc.)
            # Matches: "admin",  OR  "admin", "root", "api"  OR  "admin"
            if re.match(r'^(?:["\'][\w\-\.@]+["\'],?\s*)+$', stripped):
                continue

            for compiled_pattern, weak_password in self._compiled_weak_patterns:
                match = compiled_pattern.search(line)

                if match:
                    # Check if suppressed via inline comment
                    suppression_matcher = self._get_suppression_matcher(code_file.path)
                    if suppression_matcher and suppression_matcher.is_suppressed(
                        line=line_num,
                        rule=self.id,
                        file_path=str(code_file.path),
                        code=code_file.content,
                    ):
                        logger.debug(
                            "weak_password_finding_suppressed_inline",
                            line=line_num,
                            rule=self.id,
                            file=code_file.path,
                        )
                        break  # Skip this finding

                    findings.append(
                        CheckFinding(
                            check_id=self.id,
                            check_name=self.name,
                            severity=CheckSeverity.HIGH,  # High, not critical
                            message=f"Common weak password detected: '{weak_password}'",
                            location=f"{code_file.path}:{line_num}",
                            code_snippet=self._mask_password(line.strip()),
                            suggestion=(
                                "Never use common passwords. Use strong, unique passwords:\n"
                                "✅ GOOD: Generated password from password manager\n"
                                "✅ GOOD: Environment variable with secure value\n"
                                f"❌ BAD: password = '{weak_password}' (easily guessed)"  # warden-ignore
                            ),
                            documentation_url="https://owasp.org/www-community/vulnerabilities/Use_of_hard-coded_password",
                            # Lower confidence for common-word matches vs hardcoded literal patterns
                            pattern_confidence=0.20 if is_test else 0.72,
                        )
                    )
                    break

        return findings

    def _mask_password(self, line: str) -> str:
        """Mask passwords in line for display."""
        # Mask quoted strings that look like passwords
        return re.sub(r'(["\'])([^"\']{3,})(["\'])', r"\1***REDACTED***\3", line)
