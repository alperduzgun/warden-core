"""
Validation Check base class - Granular validation rules.

A Check is a specific validation rule within a Frame.
Both Frames and Checks are pluggable and modular.

Hierarchy:
    Frame (Strategy)
      └── Check (Specific Rule)
          ├── Built-in checks (shipped with frame)
          ├── Official checks (Warden team)
          └── Community checks (pluggable!)

Example:
    SecurityFrame
      ├── SQLInjectionCheck (built-in)
      ├── XSSCheck (built-in)
      ├── SecretsCheck (built-in)
      └── MyCompanyAPIKeyCheck (community - pluggable!)
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any, Literal

from warden.shared.infrastructure.logging import get_logger

logger = get_logger(__name__)


class CheckSeverity(str, Enum):
    """
    Check severity level.

    Determines how critical a check failure is.
    """

    CRITICAL = "critical"  # Block PR, must fix
    HIGH = "high"  # Strongly recommend fix
    MEDIUM = "medium"  # Recommend fix
    LOW = "low"  # Nice to fix
    INFO = "info"  # Informational only


@dataclass
class CheckContext:
    """
    Unified context object passed to every validation check.
    Populated incrementally across the context-aware rebuild steps.
    """

    file_type: Literal["src", "test", "config", "example"] = "src"
    imports: list[str] = field(default_factory=list)
    framework: str | None = None
    project_deps: frozenset[str] = field(default_factory=frozenset)
    linter_suppressions: dict[int, set[str]] = field(default_factory=dict)
    taint_paths_for_file: list[Any] = field(default_factory=list)
    library_catalog: Any | None = None
    is_test_file: bool = False


@dataclass
class CheckFinding:
    """
    A single finding from a check.

    More granular than Frame-level Finding.
    """

    check_id: str
    check_name: str
    severity: CheckSeverity
    message: str
    location: str  # file:line or file:line:column
    code_snippet: str | None = None
    suggestion: str | None = None  # How to fix
    documentation_url: str | None = None  # Link to docs
    is_blocker: bool = False  # ⚠️ NEW: Individual blocker status
    machine_context_raw: dict | None = None  # To bypass fragile LLM list mappings
    # Pattern match confidence (0.0-1.0). Set by checks that perform context-aware
    # matching. None means the check did not assign a confidence (treated as 1.0
    # for backward compatibility with existing deterministic checks).
    pattern_confidence: float | None = None
    # Dimensions of context that were consulted when producing this finding.
    context_dimensions_checked: list[str] = field(default_factory=list)

    def add_dimension(self, dim: str) -> None:
        """Record that a context dimension was checked."""
        if dim not in self.context_dimensions_checked:
            self.context_dimensions_checked.append(dim)

    def to_json(self) -> dict[str, Any]:
        """Serialize to Panel JSON."""
        result = {
            "checkId": self.check_id,
            "checkName": self.check_name,
            "severity": self.severity.value,
            "message": self.message,
            "location": self.location,
            "codeSnippet": self.code_snippet,
            "suggestion": self.suggestion,
            "documentationUrl": self.documentation_url,
            "isBlocker": self.is_blocker,
        }
        if self.pattern_confidence is not None:
            result["patternConfidence"] = self.pattern_confidence
        if self.context_dimensions_checked:
            result["contextDimensionsChecked"] = self.context_dimensions_checked
        return result


@dataclass
class CheckResult:
    """
    Result from a single check execution.

    A Frame aggregates multiple CheckResults.
    """

    check_id: str
    check_name: str
    passed: bool
    findings: list[CheckFinding]
    duration: float = 0.0  # in seconds
    metadata: dict[str, Any] | None = None

    @property
    def critical_count(self) -> int:
        """Count of critical findings."""
        return sum(1 for f in self.findings if f.severity == CheckSeverity.CRITICAL)

    @property
    def high_count(self) -> int:
        """Count of high severity findings."""
        return sum(1 for f in self.findings if f.severity == CheckSeverity.HIGH)

    def to_json(self) -> dict[str, Any]:
        """Serialize to Panel JSON."""
        return {
            "checkId": self.check_id,
            "checkName": self.check_name,
            "passed": self.passed,
            "findings": [f.to_json() for f in self.findings],
            "duration": self.duration,
            "metadata": self.metadata,
        }


class ValidationCheck(ABC):
    """
    Base class for validation checks (pluggable rules).

    A Check is a specific validation rule within a Frame.
    Community can create custom checks and plug them into existing frames.

    Example (Built-in Check):
        class SQLInjectionCheck(ValidationCheck):
            id = "sql-injection"
            name = "SQL Injection Detection"
            severity = CheckSeverity.CRITICAL

            async def execute_async(self, code_file: CodeFile) -> CheckResult:
                # Check for SQL injection patterns
                pass

    Example (Community Check):
        class MyCompanyAPIKeyCheck(ValidationCheck):
            id = "mycompany-api-key"
            name = "MyCompany API Key Detection"
            severity = CheckSeverity.CRITICAL

            async def execute_async(self, code_file: CodeFile) -> CheckResult:
                # Check for company-specific API key patterns
                pass

    Check Discovery:
        - Entry points: [tool.poetry.plugins."warden.checks.security"]
        - Directory-based: ~/.warden/checks/security/
        - Registered programmatically: frame.register_check(MyCheck())
    """

    # Required metadata
    id: str = "unnamed-check"
    name: str = "Unnamed Check"
    description: str = "No description provided"
    severity: CheckSeverity = CheckSeverity.MEDIUM

    # Optional metadata
    version: str = "0.0.0"
    author: str = "Unknown"
    enabled_by_default: bool = True

    # Configuration
    config: dict[str, Any]

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        """
        Initialize check with optional configuration.

        Args:
            config: Check-specific configuration
        """
        self.config = config or {}
        self._validate_metadata()

        # Suppression matcher (lazily initialized)
        self._suppression_matcher: Any | None = None
        self._project_root: Path | None = None

    def _validate_metadata(self) -> None:
        """Validate required metadata is present."""
        if self.id == "unnamed-check":
            raise ValueError(f"{self.__class__.__name__} must define 'id' attribute")

        if self.name == "Unnamed Check":
            raise ValueError(f"{self.__class__.__name__} must define 'name' attribute")

    @abstractmethod
    async def execute_async(self, code_file: CodeFile, context: CheckContext | None = None) -> CheckResult:  # type: ignore[name-defined]
        """
        Execute validation check on code file.

        Args:
            code_file: Code file to validate
            context: Optional unified CheckContext. Checks may use this for import
                     resolution, constant propagation, cross-file taint tracking,
                     linter suppression annotations, and library semantics.
                     Always guard with ``if context is not None``.

        Returns:
            CheckResult with findings

        Implementation Guidelines:
            - Execute quickly (< 5 seconds for single check)
            - Return CheckResult even on partial failure
            - Use CheckFinding for each issue found
            - Provide actionable suggestions
        """
        pass

    def is_enabled(self, frame_config: dict[str, Any] | None = None) -> bool:
        """
        Check if this check is enabled.

        Args:
            frame_config: Frame-level configuration

        Returns:
            True if check should run
        """
        if frame_config is None:
            return self.enabled_by_default

        # Check if explicitly enabled/disabled in config
        check_config = frame_config.get("checks", {})

        # Handle list format (list of enabled check IDs)
        if isinstance(check_config, list):
            return self.id in check_config

        # Handle dict format (map of check ID to config)
        if self.id in check_config:
            return check_config[self.id].get("enabled", self.enabled_by_default)

        return self.enabled_by_default

    def _find_project_root(self, file_path: str | Path) -> Path | None:
        """
        Find project root by looking for .warden directory in parent paths.

        Args:
            file_path: Path to the code file

        Returns:
            Path to project root or None if not found
        """
        try:
            current = Path(file_path).resolve()
            if current.is_file():
                current = current.parent

            # Look for .warden directory in parent paths
            for parent in [current] + list(current.parents):
                warden_dir = parent / ".warden"
                if warden_dir.exists() and warden_dir.is_dir():
                    return parent

            # Fallback to current working directory
            cwd = Path.cwd()
            warden_dir = cwd / ".warden"
            if warden_dir.exists() and warden_dir.is_dir():
                return cwd

            return None
        except Exception as e:
            logger.warning("project_root_detection_failed", error=str(e))
            return None

    def _get_suppression_matcher(self, file_path: str | Path) -> Any | None:
        """
        Get or initialize suppression matcher.

        Args:
            file_path: Path to the code file (used to find project root)

        Returns:
            SuppressionMatcher instance or None if initialization fails
        """
        if self._suppression_matcher is not None:
            return self._suppression_matcher

        try:
            from warden.suppression.config_loader import load_suppression_config
            from warden.suppression.matcher import SuppressionMatcher

            # Find project root if not already cached
            if self._project_root is None:
                self._project_root = self._find_project_root(file_path)

            if self._project_root is None:
                logger.debug("suppression_disabled_no_project_root", check=self.id)
                return None

            # Load suppression config
            config = load_suppression_config(project_root=self._project_root)
            self._suppression_matcher = SuppressionMatcher(config)

            logger.debug(
                "suppression_matcher_initialized",
                check=self.id,
                project_root=str(self._project_root),
            )

            return self._suppression_matcher
        except Exception as e:
            logger.warning("suppression_matcher_init_failed", check=self.id, error=str(e))
            return None

    def _annotate_findings(self, findings: list[CheckFinding], context: CheckContext | None) -> None:
        """
        Populate ``context_dimensions_checked`` on every finding.
        Called automatically by frames after check execution.
        """
        dims: list[str] = ["regex-line-scan"]
        if context:
            dims.append("check-context-present")
            if context.is_test_file:
                dims.append("test-file-checked")
            if context.linter_suppressions:
                dims.append("linter-suppressions-present")
            if context.library_catalog:
                dims.append("library-catalog-checked")
            if context.taint_paths_for_file:
                dims.append("taint-paths-available")
        for finding in findings:
            for d in dims:
                finding.add_dimension(d)

    def __repr__(self) -> str:
        """String representation for logging."""
        return f"{self.__class__.__name__}(id={self.id}, name={self.name}, severity={self.severity.value})"


class CheckRegistry:
    """
    Registry for validation checks.

    Manages check discovery, registration, and retrieval.
    Each frame has its own CheckRegistry.
    """

    def __init__(self) -> None:
        """Initialize check registry."""
        self._checks: dict[str, ValidationCheck] = {}

    def register(self, check: ValidationCheck) -> None:
        """
        Register a check.

        Args:
            check: ValidationCheck instance

        Raises:
            ValueError: If check with same ID already registered
        """
        if check.id in self._checks:
            raise ValueError(f"Check {check.id} already registered")

        self._checks[check.id] = check

    def unregister(self, check_id: str) -> None:
        """
        Unregister a check.

        Args:
            check_id: Check ID to unregister
        """
        if check_id in self._checks:
            del self._checks[check_id]

    def get(self, check_id: str) -> ValidationCheck | None:
        """
        Get check by ID.

        Args:
            check_id: Check ID

        Returns:
            ValidationCheck instance or None
        """
        return self._checks.get(check_id)

    def get_all(self) -> list[ValidationCheck]:
        """
        Get all registered checks.

        Returns:
            List of ValidationCheck instances
        """
        return list(self._checks.values())

    def get_enabled(self, frame_config: dict[str, Any] | None = None) -> list[ValidationCheck]:
        """
        Get all enabled checks.

        Args:
            frame_config: Frame-level configuration

        Returns:
            List of enabled ValidationCheck instances
        """
        return [check for check in self._checks.values() if check.is_enabled(frame_config)]

    def __len__(self) -> int:
        """Number of registered checks."""
        return len(self._checks)

    def __contains__(self, check_id: str) -> bool:
        """Check if check is registered."""
        return check_id in self._checks


# ============================================================================
# CodeFile (temporary import - will be moved to shared/domain)
# ============================================================================

from warden.validation.domain.frame import CodeFile
