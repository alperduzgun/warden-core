"""
Suppression matcher for checking if issues should be suppressed.

Main class:
- SuppressionMatcher: Checks if a specific line/rule should be suppressed

Supports:
- Inline comments (# warden-ignore, // warden-ignore, /* warden-ignore */)
- Configuration-based suppression
- Global rule suppression
- File pattern matching
"""

import re

from warden.suppression.models import SuppressionConfig


class SuppressionMatcher:
    """
    Matches suppressions against code locations.

    Checks suppressions in priority order:
    1. Global rules
    2. Ignored files
    3. Configuration entries
    4. Inline comments (warden-ignore, noqa, nosec)
    """

    # Map ruff / bandit rule codes to warden check IDs.
    _LINT_ALIAS_TABLE: dict[str, str] = {
        "S608": "sql-injection",
        "B608": "sql-injection",
        "S105": "hardcoded-password",
        "B105": "hardcoded-password",
        "S107": "hardcoded-secret",
        "B107": "hardcoded-secret",
        "S301": "unsafe-pickle",
        "B301": "unsafe-pickle",
        "S307": "unsafe-eval",
        "B307": "unsafe-eval",
    }

    def __init__(self, config: SuppressionConfig | None = None):
        """
        Initialize suppression matcher.

        Args:
            config: Suppression configuration (default: empty config)
        """
        self.config = config or SuppressionConfig()

        # Compile inline comment patterns
        self._inline_patterns = [
            # Python-style: # warden-ignore or # warden-ignore: rule1, rule2
            re.compile(r"#\s*warden-ignore(?:\s*:\s*(.+?))?\s*$"),
            # JavaScript-style: // warden-ignore or // warden-ignore: rule1, rule2
            re.compile(r"//\s*warden-ignore(?:\s*:\s*(.+?))?\s*$"),
            # Multi-line comment: /* warden-ignore */ or /* warden-ignore: rule1 */
            re.compile(r"/\*\s*warden-ignore(?:\s*:\s*(.+?))?\s*\*/"),
            # noqa / nosec (Python-style)
            re.compile(r"#\s*(noqa|nosec)(?:\s*[:=]?\s*([A-Z]\d+(?:[,\s]+[A-Z]\d+)*))?\s*$"),
            # noqa / nosec (JS-style)
            re.compile(r"//\s*(noqa|nosec)(?:\s*[:=]?\s*([A-Z]\d+(?:[,\s]+[A-Z]\d+)*))?\s*$"),
        ]

    def is_suppressed(
        self,
        line: int,
        rule: str,
        file_path: str | None = None,
        code: str | None = None,
    ) -> bool:
        """
        Check if a specific line/rule should be suppressed.

        Args:
            line: Line number (1-indexed)
            rule: Rule name to check
            file_path: Optional file path
            code: Optional source code (for inline comment parsing)

        Returns:
            True if suppressed, False otherwise
        """
        # Check if config is disabled
        if not self.config.enabled:
            return False

        # Priority 1: Global rules
        if self.config.is_rule_globally_suppressed(rule):
            return True

        # Priority 2: Ignored files
        if file_path and self.config.is_file_ignored(file_path):
            return True

        # Priority 3: Configuration entries
        for entry in self.config.entries:
            if not entry.enabled:
                continue

            # Check if entry matches this location
            if entry.matches_location(file_path=file_path, line_number=line):
                # Check if entry suppresses this rule
                if entry.matches_rule(rule):
                    return True

        # Priority 4: Inline comments
        if code:
            suppressed_rules = self._parse_inline_suppression(code, line)
            if suppressed_rules is not None:
                # Empty set means suppress all rules
                if len(suppressed_rules) == 0:
                    return True
                # Check if rule is in the set
                if rule in suppressed_rules:
                    return True

        return False

    def get_suppression_reason(
        self,
        line: int,
        rule: str,
        file_path: str | None = None,
        code: str | None = None,
    ) -> str | None:
        """
        Get the reason why a line/rule is suppressed.

        Args:
            line: Line number (1-indexed)
            rule: Rule name
            file_path: Optional file path
            code: Optional source code

        Returns:
            Reason string if suppressed, None otherwise
        """
        # Check if config is disabled
        if not self.config.enabled:
            return None

        # Priority 1: Global rules
        if self.config.is_rule_globally_suppressed(rule):
            return f"Rule '{rule}' is globally suppressed"

        # Priority 2: Ignored files
        if file_path and self.config.is_file_ignored(file_path):
            return f"File '{file_path}' is ignored"

        # Priority 3: Configuration entries
        for entry in self.config.entries:
            if not entry.enabled:
                continue

            if entry.matches_location(file_path=file_path, line_number=line) and entry.matches_rule(rule):
                if entry.reason:
                    return entry.reason
                return f"Suppressed by configuration entry '{entry.id}'"

        # Priority 4: Inline comments
        if code:
            suppressed_rules = self._parse_inline_suppression(code, line)
            if suppressed_rules is not None and (len(suppressed_rules) == 0 or rule in suppressed_rules):
                return "Suppressed by inline comment"

        return None

    def _parse_inline_suppression(self, code: str, line: int) -> set[str] | None:
        """
        Parse inline suppression comment from code.

        Args:
            code: Source code
            line: Line number (1-indexed)

        Returns:
            Set of suppressed rules, or empty set if all rules suppressed,
            or None if no suppression found
        """
        if not code or line <= 0:
            return None

        lines = code.split("\n")
        if line > len(lines):
            return None

        line_content = lines[line - 1]

        # Safety: Skip extremely long lines to prevent ReDoS
        if len(line_content) > 4096:
            return None

        # Try each pattern
        for pattern in self._inline_patterns:
            match = pattern.search(line_content)
            if match:
                raw = match.group(1)
                # noqa / nosec patterns put the keyword in group(1) and codes in group(2)
                if raw in ("noqa", "nosec"):
                    rules_str = match.group(2) if match.lastindex and match.lastindex >= 2 else None
                else:
                    rules_str = raw

                if rules_str:
                    # Specific rules — split on comma, semicolon, or whitespace
                    raw_rules = [rule.strip() for rule in re.split(r"[,;\s]+", rules_str) if rule.strip()]
                    # Map lint aliases (S608 → sql-injection, etc.)
                    mapped_rules: set[str] = set()
                    for rr in raw_rules:
                        mapped = self._LINT_ALIAS_TABLE.get(rr, rr)
                        mapped_rules.add(mapped)
                    return mapped_rules
                else:
                    # Suppress all rules
                    return set()

        return None

    def add_inline_suppression(
        self,
        code: str,
        line: int,
        rules: list[str] | None = None,
        comment_style: str = "#",
    ) -> str:
        """
        Add inline suppression comment to code.

        Args:
            code: Source code
            line: Line number (1-indexed)
            rules: Optional list of specific rules to suppress (None = all)
            comment_style: Comment style ('#' or '//')

        Returns:
            Modified code with suppression comment added
        """
        if not code or line <= 0:
            return code

        lines = code.split("\n")
        if line > len(lines):
            return code

        line_content = lines[line - 1]

        # Check if already has suppression
        if self._parse_inline_suppression(code, line) is not None:
            return code

        # Build suppression comment
        if rules:
            suppression = f"warden-ignore: {', '.join(rules)}"
        else:
            suppression = "warden-ignore"

        # Add comment to line
        modified_line = f"{line_content}  {comment_style} {suppression}"
        lines[line - 1] = modified_line

        return "\n".join(lines)

    def remove_inline_suppression(self, code: str, line: int) -> str:
        """
        Remove inline suppression comment from code.

        Args:
            code: Source code
            line: Line number (1-indexed)

        Returns:
            Modified code with suppression comment removed
        """
        if not code or line <= 0:
            return code

        lines = code.split("\n")
        if line > len(lines):
            return code

        line_content = lines[line - 1]

        # Remove suppression patterns
        modified_line = line_content
        for pattern in self._inline_patterns:
            modified_line = pattern.sub("", modified_line)

        # Clean up trailing whitespace
        modified_line = modified_line.rstrip()

        lines[line - 1] = modified_line
        return "\n".join(lines)

    def get_suppressed_lines(self, code: str) -> dict[int, set[str]]:
        """
        Get all lines with inline suppressions.

        Args:
            code: Source code

        Returns:
            Dictionary mapping line numbers to sets of suppressed rules
            (empty set means all rules suppressed)
        """
        if not code:
            return {}

        result: dict[int, set[str]] = {}
        lines = code.split("\n")

        for line_num, _line_content in enumerate(lines, start=1):
            suppressed_rules = self._parse_inline_suppression(code, line_num)
            if suppressed_rules is not None:
                result[line_num] = suppressed_rules

        return result
