"""
Security Frame - Main frame class.

Detects SQL injection, XSS, secrets, and other security vulnerabilities.
Uses AST analysis, taint tracking, data flow analysis, and LLM verification.
"""

from __future__ import annotations

import html
import time
from typing import TYPE_CHECKING, Any

from warden.pipeline.application.orchestrator.result_aggregator import normalize_finding_to_dict
from warden.shared.infrastructure.logging import get_logger
from warden.validation.domain.check import CheckContext, CheckRegistry, CheckResult, ValidationCheck
from warden.suppression.matcher import SuppressionMatcher
from warden.validation.frames.security.library_catalog import LibraryCatalog
from warden.validation.domain.enums import (
    FrameApplicability,
    FrameCategory,
    FramePriority,
    FrameScope,
)
from warden.validation.domain.frame import (
    CodeFile,
    Finding,
    FrameResult,
    MachineContext,
    Remediation,
    ValidationFrame,
)
from warden.validation.domain.mixins import BatchExecutable, CodeGraphAware, TaintAware
from warden.validation.infrastructure.check_loader import CheckLoader

from .ast_analyzer import extract_ast_context, format_ast_context
from .batch_processor import batch_verify_security_findings

if TYPE_CHECKING:
    from warden.pipeline.domain.pipeline_context import PipelineContext
from .data_flow_analyzer import analyze_data_flow, format_data_flow_context

logger = get_logger(__name__)

_MAX_CODE_FILE_BYTES: int = 256 * 1024  # 256 KB — prevents OOM on large/generated files


class SecurityFrame(ValidationFrame, BatchExecutable, TaintAware, CodeGraphAware):
    """
    Security validation frame - Critical security checks.

    This frame detects common security vulnerabilities:
    - SQL injection
    - XSS (Cross-Site Scripting)
    - Hardcoded secrets/credentials
    - Insecure patterns

    Priority: CRITICAL (blocks PR on failure)
    Applicability: All languages

    Implements:
    - BatchExecutable: For optimized batch processing with LLM call reduction
    """

    # Required metadata
    frame_id = "security"  # Class-level access: SecurityFrame.frame_id == "security"
    name = "Security Analysis"
    description = "Detects SQL injection, XSS, secrets, and other security vulnerabilities"
    category = FrameCategory.GLOBAL
    priority = FramePriority.CRITICAL
    scope = FrameScope.FILE_LEVEL
    is_blocker = True  # Block PR if critical security issues found
    version = "2.2.0"  # v2.2: Added source-to-sink taint analysis
    author = "Warden Team"
    applicability = [FrameApplicability.ALL]  # Applies to all languages
    minimum_triage_lane: str = "middle_lane"  # Skip FAST files; LLM-heavy frame

    def __init__(self, config: dict[str, Any] | None = None) -> None:
        """
        Initialize SecurityFrame with checks.

        Args:
            config: Frame configuration
        """
        super().__init__(config)

        # Shared taint paths (injected by pipeline via TaintAware mixin)
        self._taint_paths: dict[str, list] = {}

        # CodeGraphAware: injected by FrameRunner before execution
        self._code_graph: Any = None
        self._gap_report: Any = None

        # Standalone cross-file context (built lazily from filesystem when pipeline context absent)
        self._standalone_cross_file_ctx: Any | None = None

        # Check registry
        self.checks = CheckRegistry()

        # Register built-in checks
        self._register_builtin_checks()

        # Discover and register community checks
        self._discover_community_checks()

    def _register_builtin_checks(self) -> None:
        """Register built-in security checks."""
        import sys
        from pathlib import Path

        # Add current directory to path to allow imports from _internal
        current_dir = str(Path(__file__).parent)
        if current_dir not in sys.path:
            sys.path.append(current_dir)

        try:
            from _internal.crypto_check import WeakCryptoCheck
            from _internal.csrf_check import CSRFCheck
            from _internal.hardcoded_password_check import (
                HardcodedPasswordCheck,
            )
            from _internal.http_security_check import HTTPSecurityCheck
            from _internal.jwt_check import JWTMisconfigCheck
            from _internal.secrets_check import SecretsCheck
            from _internal.phantom_package_check import PhantomPackageCheck
            from _internal.sql_injection_check import SQLInjectionCheck
            from _internal.stale_api_check import StaleAPICheck
            from _internal.xss_check import XSSCheck
            from _internal.open_redirect_check import OpenRedirectCheck
            from _internal.sensitive_logging_check import SensitiveLoggingCheck
            from _internal.path_traversal_check import PathTraversalCheck
            from _internal.cross_file_taint_check import CrossFileTaintCheck
            # AST-based replacements (feature-flagged)
            from _internal.sql_injection_check_ast import SQLInjectionASTCheck
            from _internal.hardcoded_password_check_ast import HardcodedPasswordASTCheck
            from _internal.sensitive_logging_check_ast import SensitiveLoggingASTCheck
            from _internal.eval_detection_ast import EvalDetectionASTCheck
        except ImportError:
            logger.error("Failed to import internal checks")
            return

        use_ast = self.config.get("use_ast_checks", False)

        # Register all built-in checks
        if use_ast:
            self.checks.register(SQLInjectionASTCheck(self.config.get("sql_injection", {})))
            self.checks.register(HardcodedPasswordASTCheck(self.config.get("hardcoded_password", {})))
            self.checks.register(SensitiveLoggingASTCheck(self.config.get("sensitive_logging", {})))
            self.checks.register(EvalDetectionASTCheck(self.config.get("eval_detection", {})))
        else:
            self.checks.register(SQLInjectionCheck(self.config.get("sql_injection", {})))
            self.checks.register(HardcodedPasswordCheck(self.config.get("hardcoded_password", {})))
            self.checks.register(SensitiveLoggingCheck(self.config.get("sensitive_logging", {})))

        self.checks.register(XSSCheck(self.config.get("xss", {})))
        self.checks.register(SecretsCheck(self.config.get("secrets", {})))
        self.checks.register(HTTPSecurityCheck(self.config.get("http_security", {})))
        self.checks.register(CSRFCheck(self.config.get("csrf", {})))
        self.checks.register(WeakCryptoCheck(self.config.get("weak_crypto", {})))
        self.checks.register(JWTMisconfigCheck(self.config.get("jwt_misconfiguration", {})))
        self.checks.register(PhantomPackageCheck(self.config.get("phantom_package", {})))
        self.checks.register(StaleAPICheck(self.config.get("stale_api", {})))
        self.checks.register(OpenRedirectCheck(self.config.get("open_redirect", {})))
        self.checks.register(PathTraversalCheck(self.config.get("path_traversal", {})))
        self.checks.register(CrossFileTaintCheck(self.config.get("cross_file_taint", {})))

        logger.info(
            "builtin_checks_registered",
            frame=self.name,
            count=len(self.checks),
        )

    def _discover_community_checks(self) -> None:
        """Discover and register external checks."""
        loader = CheckLoader(frame_id=self.frame_id)
        external_checks = loader.discover_all()

        for check_class in external_checks:
            try:
                # Get check-specific config from frame config
                check_config = self.config.get("checks", {}).get(
                    check_class.id,
                    {},  # type: ignore[attr-defined]
                )
                check_instance = check_class(config=check_config)
                self.checks.register(check_instance)

                logger.info(
                    "community_check_registered",
                    frame=self.name,
                    check=check_instance.name,
                )
            except (ImportError, AttributeError, TypeError, ValueError) as e:
                logger.error(
                    "community_check_registration_failed",
                    frame=self.name,
                    check=check_class.__name__ if hasattr(check_class, "__name__") else "unknown",
                    error=str(e),
                )

    def set_taint_paths(self, taint_paths: dict[str, list]) -> None:
        """TaintAware implementation — receive shared taint analysis results."""
        self._taint_paths = taint_paths

    def set_code_graph(self, code_graph: Any, gap_report: Any) -> None:
        """CodeGraphAware implementation — receive CodeGraph and GapReport."""
        self._code_graph = code_graph
        self._gap_report = gap_report

    def _build_standalone_cross_file_ctx(self, code_file: CodeFile) -> Any | None:
        """
        Build a CrossFileContext from the filesystem when no pipeline context is available.

        Scans sibling Python files in the same project to extract import graph and
        exported constants so checks can resolve cross-file references.
        Cached after first build.
        """
        if self._standalone_cross_file_ctx is not None:
            return self._standalone_cross_file_ctx

        try:
            from pathlib import Path

            from warden.analysis.services.cross_file_analyzer import CrossFileAnalyzer
            from warden.validation.domain.frame import CodeFile as CF

            # Determine project root: walk up to find .warden dir
            file_path = Path(code_file.path)
            project_root = None
            for parent in [file_path.parent] + list(file_path.parent.parents):
                if (parent / ".warden").exists():
                    project_root = parent
                    break
            if project_root is None:
                project_root = file_path.parent

            # Collect sibling Python files (limit to prevent slow scans)
            py_files = list(project_root.rglob("*.py"))
            # Exclude large dirs, test dirs, venv
            skip_parts = {".venv", "venv", "__pycache__", ".git", "node_modules", "dist", "build"}
            py_files = [
                f for f in py_files
                if not any(p in skip_parts for p in f.parts)
            ][:50]  # Cap at 50 files for performance

            if not py_files:
                return None

            sibling_files: list[CF] = []
            for p in py_files:
                try:
                    content = p.read_bytes()[:_MAX_CODE_FILE_BYTES].decode("utf-8", errors="ignore")
                    sibling_files.append(CF(path=str(p), content=content, language="python"))
                except OSError:
                    continue

            analyzer = CrossFileAnalyzer(project_root)
            ctx = analyzer.analyze(sibling_files)
            self._standalone_cross_file_ctx = ctx

            logger.debug(
                "standalone_cross_file_ctx_built",
                files=len(sibling_files),
                imports=sum(len(v) for v in ctx.import_graph.values()),
                exported_values=sum(len(v) for v in ctx.exported_values.values()),
            )
            return ctx

        except Exception as e:
            logger.debug("standalone_cross_file_ctx_failed", error=str(e))
            return None

    async def execute_async(self, code_file: CodeFile, context: PipelineContext | None = None) -> FrameResult:
        """
        Execute all security checks on code file.

        Args:
            code_file: Code file to validate
            context: Optional pipeline context (Tier 2: Context-Awareness)

        Returns:
            FrameResult with aggregated findings from all checks
        """
        start_time = time.perf_counter()

        # Skip empty / whitespace-only files — defense-in-depth guard.
        if not code_file.content or not code_file.content.strip():
            logger.debug("security_frame_skipped_empty_file", file_path=code_file.path)
            return FrameResult(
                frame_id=self.frame_id,
                frame_name=self.name,
                status="passed",
                duration=0.0,
                issues_found=0,
                is_blocker=False,
                findings=[],
                metadata={"skipped": True, "reason": "empty_file"},
            )

        logger.info(
            "security_frame_started",
            file_path=code_file.path,
            language=code_file.language,
            enabled_checks=len(self.checks.get_enabled(self.config)),
        )

        # Get enabled checks
        enabled_checks = self.checks.get_enabled(self.config)

        # STEP 0.5: Resolve cross-file context for checks
        # Prefer pipeline-provided cross_file_context; fall back to standalone filesystem scan.
        cross_file_ctx = getattr(context, "cross_file_context", None)
        if cross_file_ctx is None and code_file.language in ("python",):
            cross_file_ctx = self._build_standalone_cross_file_ctx(code_file)

        # Build lightweight CrossFileCheckContext that checks can consume
        check_context: Any = None
        if cross_file_ctx is not None:
            try:
                from warden.analysis.services.cross_file_analyzer import CrossFileCheckContext
                check_context = CrossFileCheckContext.from_cross_file_ctx(
                    cross_file_ctx, code_file.path
                )
            except Exception as e:
                logger.debug("check_context_build_failed", error=str(e))
                check_context = cross_file_ctx  # Fallback: pass raw ctx

        # Determine file role
        path_str = str(code_file.path).lower()
        filename = path_str.split("/")[-1]
        is_test = (
            "/tests/" in path_str
            or "/test/" in path_str
            or filename.startswith("test_")
            or filename.endswith("_test.py")
            or filename == "conftest.py"
        )

        # Build unified CheckContext for all security checks
        ctx = CheckContext(
            file_type="test" if is_test else "src",
            framework=getattr(context, "framework", None).value if getattr(context, "framework", None) else None,
            taint_paths_for_file=getattr(context, "taint_paths", {}).get(str(code_file.path), []) if context else [],
            is_test_file=is_test,
        )
        if check_context is not None:
            ctx.imports = getattr(check_context, "imports", [])

        # Parse inline linter suppressions (noqa, nosec, warden-ignore) once per file
        suppression_matcher = SuppressionMatcher(config=None)
        ctx.linter_suppressions = suppression_matcher.get_suppressed_lines(code_file.content)

        # Attach library-semantics catalog
        ctx.library_catalog = LibraryCatalog.load()

        # STEP 1: Execute pattern checks
        check_results: list[CheckResult] = []
        for check in enabled_checks:
            try:
                logger.debug(
                    "check_executing",
                    frame=self.name,
                    check=check.name,
                    file_path=code_file.path,
                )

                result = await check.execute_async(code_file, ctx)
                check._annotate_findings(result.findings, ctx)
                check_results.append(result)

                logger.debug(
                    "check_completed",
                    frame=self.name,
                    check=check.name,
                    passed=result.passed,
                    findings_count=len(result.findings),
                )

            except (RuntimeError, ValueError, TypeError) as e:
                logger.error(
                    "check_execution_failed",
                    frame=self.name,
                    check=check.name,
                    error=str(e),
                )
                # Continue with other checks even if one fails

        # STEP 2: Tree-sitter AST Analysis (Structural Vulnerability Detection)
        ast_context: dict[str, Any] = {}
        try:
            ast_context = await extract_ast_context(code_file)
        except Exception as e:
            logger.debug("ast_extraction_failed", error=str(e))

        # STEP 2.5: Taint Analysis (Source-to-Sink tracking)
        # Prefer shared results from TaintAnalysisService (pipeline pre-computed).
        # Fallback: inline analysis for standalone mode (no pipeline) or missing files.
        _TAINT_SUPPORTED_LANGUAGES = {"python", "javascript", "typescript", "go", "java"}
        taint_paths: list = []
        if code_file.language in _TAINT_SUPPORTED_LANGUAGES:
            if self._taint_paths and code_file.path in self._taint_paths:
                taint_paths = self._taint_paths[code_file.path]
                logger.debug("taint_from_shared_service", count=len(taint_paths), file=code_file.path)
            else:
                # Fallback: standalone mode (no pipeline) or file not in shared results
                try:
                    from pathlib import Path

                    from ._internal.taint_analyzer import TaintAnalyzer
                    from ._internal.taint_catalog import TaintCatalog

                    project_root = context.project_root if context and context.project_root else Path.cwd()
                    taint_config = self.config.get("taint", {})
                    catalog = TaintCatalog.load(project_root)
                    taint_analyzer = TaintAnalyzer(catalog=catalog, taint_config=taint_config)
                    taint_paths = taint_analyzer.analyze(code_file.content, code_file.language)
                    if taint_paths:
                        logger.info("taint_paths_detected", count=len(taint_paths), file=code_file.path)
                except Exception as e:
                    logger.debug("taint_analysis_failed", error=str(e))

        # STEP 3: LSP Data Flow Analysis (Taint Tracking)
        data_flow_context: dict[str, Any] = {}
        if check_results:  # Only analyze if we have findings
            try:
                data_flow_context = await analyze_data_flow(code_file, check_results)
            except Exception as e:
                logger.debug("data_flow_analysis_failed", error=str(e))

        # STEP 4: AI-Powered Security Verification
        _llm_mc_map: list[dict | None] = []
        if hasattr(self, "llm_service") and self.llm_service:
            try:
                logger.info("executing_llm_security_check", file=code_file.path)

                # Build context-aware prompt (Tier 1: Context-Awareness)
                semantic_context = ""

                # 1. Project Intelligence Context
                if hasattr(self, "project_intelligence") and self.project_intelligence:
                    pi = self.project_intelligence
                    semantic_context += "\n[PROJECT CONTEXT]:\n"

                    # Entry points (where untrusted data enters)
                    if hasattr(pi, "entry_points") and pi.entry_points:
                        entry_points_str = ", ".join(pi.entry_points[:5])
                        semantic_context += f"Entry Points: {entry_points_str}\n"

                    # Authentication patterns detected
                    if hasattr(pi, "auth_patterns") and pi.auth_patterns:
                        auth_str = ", ".join(pi.auth_patterns[:3])
                        semantic_context += f"Auth Patterns: {auth_str}\n"

                    # Critical sinks (dangerous operations)
                    if hasattr(pi, "critical_sinks") and pi.critical_sinks:
                        sinks_str = ", ".join(pi.critical_sinks[:5])
                        semantic_context += f"Critical Sinks: {sinks_str}\n"

                    # Framework detection + security hints (reduces FPs)
                    if hasattr(pi, "detected_frameworks") and pi.detected_frameworks:
                        fw_str = ", ".join(pi.detected_frameworks[:3])
                        semantic_context += f"Framework: {fw_str}\n"
                        from warden.validation.frames.security.framework_hints import get_framework_hints
                        _fw_hints = get_framework_hints(fw_str)
                        if _fw_hints:
                            semantic_context += f"Security hints:\n{_fw_hints}\n"

                    # Architecture description (LLM-generated project overview)
                    if hasattr(pi, "architecture") and pi.architecture:
                        semantic_context += f"\n[ARCHITECTURE]:\n{pi.architecture[:300]}\n"

                    logger.debug("project_intelligence_added_to_prompt", file=code_file.path)

                # 1x. Architectural Directives (human-authored rules from .warden/architecture.md)
                if hasattr(self, "architectural_directives") and self.architectural_directives:
                    semantic_context += f"\n[ARCHITECTURAL DIRECTIVES]:\n{self.architectural_directives[:500]}\n"

                # 1a. Spec Analysis Contracts (cross-frame: SpecFrame → SecurityFrame)
                if hasattr(self, "spec_analysis") and self.spec_analysis:
                    spec = self.spec_analysis
                    contracts = spec.get("contracts", {})
                    if contracts:
                        # Find relevant contracts for this file (path match or show top 5)
                        relevant: list[dict] = []
                        for _platform, platform_contracts in contracts.items():
                            if not isinstance(platform_contracts, list):
                                continue
                            for c in platform_contracts:
                                if not isinstance(c, dict):
                                    continue
                                # Match by file path or endpoint relevance
                                c_path = c.get("file", "") or c.get("path", "")
                                if c_path and code_file.path.endswith(c_path.lstrip("/")):
                                    relevant.insert(0, c)  # File match = high priority
                                elif len(relevant) < 5:
                                    relevant.append(c)
                        if relevant:
                            semantic_context += "\n[BUSINESS LOGIC CONTRACTS]:\n"
                            for c in relevant[:5]:
                                endpoint = c.get("endpoint", c.get("name", "unknown"))
                                method = c.get("method", "")
                                desc = c.get("description", c.get("detail", ""))[:120]
                                semantic_context += f"- {method} {endpoint}: {desc}\n"
                            logger.debug("spec_analysis_added_to_prompt", file=code_file.path, contracts=len(relevant))

                # 1b. Cross-file context (import graph + value propagation)
                # Use pipeline context if available, fall back to standalone-built context (STEP 0.5)
                cross_ctx = getattr(context, "cross_file_context", None) or cross_file_ctx
                if cross_ctx:
                    from warden.analysis.services.cross_file_analyzer import CrossFileAnalyzer

                    xf_prompt = CrossFileAnalyzer(
                        context.project_root or Path.cwd()
                    ).format_cross_file_prompt(code_file.path, cross_ctx, max_tokens=400)
                    if xf_prompt:
                        semantic_context += xf_prompt + "\n"
                elif context and hasattr(context, "dependency_graph_forward"):
                    # Fallback: simple dependency names
                    rel_path = code_file.path
                    try:
                        from pathlib import Path as _P

                        if context.project_root:
                            rel_path = str(_P(code_file.path).resolve().relative_to(context.project_root))
                    except (ValueError, TypeError):
                        pass
                    deps = context.dependency_graph_forward.get(rel_path, [])
                    dependents = context.dependency_graph_reverse.get(rel_path, [])
                    if deps:
                        semantic_context += f"Depends on: {', '.join(deps[:5])}\n"
                    if dependents:
                        semantic_context += f"Depended by: {', '.join(dependents[:5])}\n"

                # 2. Prior Findings Context (cross-frame awareness) - BATCH 2: Sanitized
                if hasattr(self, "prior_findings") and self.prior_findings:
                    # Normalize and filter findings for this file
                    file_findings = []
                    for f in self.prior_findings:
                        normalized = normalize_finding_to_dict(f)
                        if normalized.get("location", "").startswith(code_file.path):
                            file_findings.append(normalized)

                    if file_findings:
                        semantic_context += "\n[PRIOR FINDINGS ON THIS FILE]:\n"
                        for finding in file_findings[:3]:  # Limit to top 3
                            # BATCH 2: SANITIZE - Escape HTML, truncate, detect injection
                            raw_msg = finding.get("message", "")
                            raw_severity = finding.get("severity", "unknown")

                            # Truncate to prevent token overflow
                            msg = html.escape(raw_msg[:200])  # Max 200 chars
                            severity = html.escape(raw_severity[:20])  # Max 20 chars

                            # Detect prompt injection attempts
                            suspicious_patterns = [
                                "ignore previous",
                                "system:",
                                "[system",
                                "override",
                                "<script",
                                "javascript:",
                            ]
                            if any(pattern in msg.lower() for pattern in suspicious_patterns):
                                logger.warning(
                                    "prompt_injection_detected",
                                    file=code_file.path,
                                    finding_id=finding.get("id", "unknown"),
                                    action="sanitized",
                                )
                                msg = "[SANITIZED: Suspicious content removed]"

                            semantic_context += f"- [{severity}] {msg}\n"

                        logger.debug("prior_findings_added_to_prompt", file=code_file.path, count=len(file_findings))

                # 3. Cross-File Context via Semantic Search
                if (
                    hasattr(self, "semantic_search_service")
                    and self.semantic_search_service
                    and self.semantic_search_service.is_available()
                ):
                    try:
                        # Build targeted query from AST signals instead of generic file path
                        _qp = []
                        for dc in ast_context.get("dangerous_calls", [])[:3]:
                            _qp.append(dc.get("function", ""))
                        for sq in ast_context.get("sql_queries", [])[:2]:
                            _qp.append(sq.get("function", ""))
                        for src in ast_context.get("input_sources", [])[:2]:
                            _qp.append(src.get("source", ""))
                        _query = " ".join(filter(None, _qp)) if _qp else f"security {code_file.language}"
                        search_results = await self.semantic_search_service.search(
                            query=_query, limit=3
                        )
                        if search_results:
                            semantic_context += "\n[Semantic Context from other files]:\n"
                            for res in search_results:
                                if res.chunk.file_path != code_file.path:
                                    semantic_context += (
                                        f"- File: {res.chunk.file_path}\n  Code: {res.chunk.content[:500]}...\n"
                                    )
                    except Exception as e:
                        logger.warning("security_semantic_search_failed", error=str(e))

                # Add Tree-sitter AST Context
                if ast_context:
                    ast_str = format_ast_context(ast_context)
                    if ast_str:
                        semantic_context += f"\n\n{ast_str}"
                        logger.debug(
                            "ast_context_added_to_llm",
                            dangerous_calls=len(ast_context.get("dangerous_calls", [])),
                            sql_queries=len(ast_context.get("sql_queries", [])),
                        )

                # Auth decorator check from cached tree-sitter parse
                _cached_parse = (code_file.metadata or {}).get("_cached_parse_result")
                if _cached_parse and getattr(_cached_parse, "ast_root", None):
                    _auth_names = {"login_required", "require_auth", "authenticated",
                                   "auth_required", "requires_auth", "jwt_required",
                                   "permission_required", "Authorize", "RequiresAuthentication"}
                    _found_auth = []

                    def _walk(n):
                        yield n
                        for c in (n.children or []):
                            yield from _walk(c)

                    for _n in _walk(_cached_parse.ast_root):
                        for _dec in (_n.attributes or {}).get("decorators", []):
                            if any(a in _dec for a in _auth_names):
                                _found_auth.append(_dec)
                    _status = f"auth_decorators={','.join(_found_auth)}" if _found_auth else "no_auth_decorator"
                    semantic_context += f"\n[AUTH_STATUS: {_status}]\n"

                # Complexity metrics from cached AST (tree-sitter)
                if _cached_parse and getattr(_cached_parse, "ast_root", None):
                    try:
                        from warden.ast.domain.enums import ASTNodeType
                        _funcs = [n for n in _walk(_cached_parse.ast_root)
                                  if getattr(n, "node_type", None) in (ASTNodeType.FUNCTION, ASTNodeType.METHOD)]
                        if _funcs:
                            from warden.cleaning.domain.base import BaseCleaningAnalyzer
                            _ba = BaseCleaningAnalyzer.__new__(BaseCleaningAnalyzer)
                            _cc = max((_ba._calculate_cyclomatic_complexity_universal(f) for f in _funcs), default=0)
                            _nd = max((_ba._calculate_nesting_depth_universal(f) for f in _funcs), default=0)
                            _pc = max((_ba._count_parameters_universal(f) for f in _funcs), default=0)
                            semantic_context += f"[COMPLEXITY: max_cyclomatic={_cc}, max_nesting={_nd}, max_params={_pc}]\n"
                    except Exception:
                        pass

                # Add LSP Data Flow Context (Taint Analysis)
                if data_flow_context:
                    data_flow_str = format_data_flow_context(data_flow_context)
                    if data_flow_str:
                        semantic_context += f"\n\n{data_flow_str}"
                        logger.debug(
                            "data_flow_context_added_to_llm",
                            tainted_paths=len(data_flow_context.get("tainted_paths", [])),
                            blast_radius=len(data_flow_context.get("blast_radius", [])),
                        )

                # Add Taint Analysis Context (source-to-sink paths)
                if taint_paths:
                    unsanitized = [p for p in taint_paths if not p.is_sanitized]
                    if unsanitized:
                        semantic_context += "\n\n[Taint Analysis - Source-to-Sink Paths (HIGH RISK)]:\n"
                        for tp in unsanitized[:5]:
                            transforms = getattr(tp, "transformations", [])
                            transform_str = f" via [{' -> '.join(transforms[:3])}]" if transforms else ""
                            semantic_context += (
                                f"  - SOURCE: {tp.source.name} (line {tp.source.line})"
                                f"{transform_str}"
                                f" -> SINK: {tp.sink.name} [{tp.sink_type}] (line {tp.sink.line})"
                                f" confidence={tp.confidence:.2f}\n"
                            )
                    sanitized = [p for p in taint_paths if p.is_sanitized]
                    if sanitized:
                        semantic_context += "\n[Taint Analysis - Sanitized Paths (lower risk)]:\n"
                        for tp in sanitized[:3]:
                            sanitizer_list = list(tp.sanitizers) if tp.sanitizers else ["unknown"]
                            semantic_context += (
                                f"  - {tp.source.name} -> {tp.sink.name} (sanitized by: {', '.join(sanitizer_list)})\n"
                            )
                    logger.debug(
                        "taint_context_added_to_llm",
                        unsanitized=len(unsanitized),
                        sanitized=len(sanitized),
                    )

                # Code graph symbol context (class/function signatures)
                if context and hasattr(context, "code_graph") and context.code_graph:
                    try:
                        from warden.analysis.services.symbol_context_formatter import (
                            format_file_symbols_for_prompt,
                        )

                        symbol_ctx = format_file_symbols_for_prompt(context.code_graph, code_file.path)
                        if symbol_ctx:
                            semantic_context += f"\n{symbol_ctx}"
                        # CALLS edges: who calls functions in this file
                        _calls = []
                        for edge in context.code_graph.edges:
                            if hasattr(edge, "relation") and str(edge.relation) == "EdgeRelation.CALLS":
                                src_file = getattr(edge, "source", "").split("::")[0] if "::" in getattr(edge, "source", "") else ""
                                tgt = getattr(edge, "target", "")
                                if src_file and src_file != code_file.path and tgt:
                                    _calls.append(f"{tgt} ← {src_file.split('/')[-1]}")
                        if _calls:
                            semantic_context += "\n[CALL GRAPH — external callers]:\n"
                            for c in _calls[:5]:
                                semantic_context += f"  {c}\n"
                    except Exception as e:
                        logger.debug("symbol_context_failed", error=str(e))

                # Extract dangerous line numbers from AST + taint for targeting
                dangerous_lines: list[int] = []
                if ast_context:
                    for call in ast_context.get("dangerous_calls", []):
                        if isinstance(call, dict) and "line" in call:
                            dangerous_lines.append(call["line"])
                    for query in ast_context.get("sql_queries", []):
                        if isinstance(query, dict) and "line" in query:
                            dangerous_lines.append(query["line"])
                    for src in ast_context.get("input_sources", []):
                        if isinstance(src, dict) and "line" in src:
                            dangerous_lines.append(src["line"])

                if taint_paths:
                    for tp in taint_paths:
                        if hasattr(tp, "source") and hasattr(tp.source, "line"):
                            dangerous_lines.append(tp.source.line)
                        if hasattr(tp, "sink") and hasattr(tp.sink, "line"):
                            dangerous_lines.append(tp.sink.line)

                from warden.shared.utils.llm_context import BUDGET_SECURITY, prepare_code_for_llm, resolve_token_budget
                from warden.shared.utils.token_utils import truncate_content_for_llm

                budget = resolve_token_budget(
                    BUDGET_SECURITY,
                    context=context,
                    code_file_metadata=code_file.metadata,
                )
                use_fast_tier = budget.is_fast_tier
                truncated_code = prepare_code_for_llm(
                    code_file.content,
                    token_budget=budget,
                    target_lines=sorted(set(dangerous_lines)) if dangerous_lines else None,
                    file_path=code_file.path,
                    context=context,
                )

                _semantic_cap = self.config.get("semantic_context_max_tokens", 1200)
                truncated_semantic = truncate_content_for_llm(
                    semantic_context,
                    max_tokens=_semantic_cap,
                    preserve_start_lines=30,
                    preserve_end_lines=10,
                )
                truncated_context = truncated_code + "\n\n" + truncated_semantic

                original_length = len(code_file.content) + len(semantic_context)
                if len(truncated_context) < original_length:
                    logger.debug(
                        "llm_prompt_truncated",
                        file=code_file.path,
                        original_length=original_length,
                        truncated_length=len(truncated_context),
                    )

                response = await self.llm_service.analyze_security_async(
                    truncated_context, code_file.language, use_fast_tier=use_fast_tier
                )
                logger.info(
                    "llm_security_response_received",
                    response_count=len(response.get("findings", [])) if response else 0,
                )

                if response and isinstance(response, dict) and "findings" in response:
                    from warden.validation.domain.check import CheckFinding, CheckSeverity

                    llm_findings = []
                    file_line_count = code_file.content.count("\n") + 1 if code_file.content else 1
                    for f in response["findings"]:
                        severity_map = {
                            "critical": CheckSeverity.CRITICAL,
                            "high": CheckSeverity.HIGH,
                            "medium": CheckSeverity.MEDIUM,
                            "low": CheckSeverity.LOW,
                        }
                        sev = f.get("severity", "medium").lower()
                        raw_line = f.get("line_number", 1)
                        try:
                            parsed_line = int(raw_line) if raw_line is not None else 1
                        except (ValueError, TypeError):
                            logger.warning(
                                "llm_line_number_invalid",
                                file=code_file.path,
                                raw_value=str(raw_line)[:50],
                            )
                            parsed_line = 1
                        if parsed_line < 1 or parsed_line > file_line_count:
                            logger.warning(
                                "llm_line_number_out_of_range",
                                file=code_file.path,
                                llm_line=raw_line,
                                max_line=file_line_count,
                            )
                        line_number = max(1, min(parsed_line, file_line_count))
                        ai_finding = CheckFinding(
                            check_id="llm-security",
                            check_name="AI Security Analysis",
                            severity=severity_map.get(sev, CheckSeverity.MEDIUM),
                            message=f.get("message", "Potential issue detected"),
                            location=f"{code_file.path}:{line_number}",
                            suggestion=f.get("detail", "AI identified a potential vulnerability."),
                            code_snippet=None,
                            machine_context_raw=f.get("_machine_context"),
                        )
                        llm_findings.append(ai_finding)

                    if llm_findings:
                        llm_result = CheckResult(
                            check_id="llm-security-check",
                            check_name="LLM Enhanced Security Analysis",
                            passed=False,
                            findings=llm_findings,
                        )
                        check_results.append(llm_result)

            except (AttributeError, RuntimeError) as e:
                logger.error("llm_security_check_failed", error=str(e))

        # Convert unsanitized taint paths to findings (shared helper)
        if taint_paths:
            taint_result = self._convert_taint_paths_to_findings(taint_paths, code_file.path)
            if taint_result:
                check_results.append(taint_result)

        all_findings = self._aggregate_findings(check_results)

        # Post-aggregation: cross-pass join — taint suppresses regex findings
        # when no tainted source→sink path exists for the same line.
        # Empty taint_paths means taint ran but found nothing dangerous:
        # every regex finding in covered categories should be suppressed.
        _CROSSPASS_CATEGORIES = {
            "sql-injection",
            "xss",
            "command-injection",
            "hardcoded-password",
            "sensitive-logging",
            "secrets",
            "path-traversal",
            "open-redirect",
            "csrf",
        }
        taint_covered_lines = set()
        for tp in taint_paths:
            if hasattr(tp, "source") and getattr(tp.source, "line", None):
                taint_covered_lines.add(tp.source.line)
            if hasattr(tp, "sink") and getattr(tp.sink, "line", None):
                taint_covered_lines.add(tp.sink.line)
        for finding in all_findings:
            if finding.detection_source != "pattern":
                continue
            # Derive check_id from finding.id format: frame_id-check_id-index
            parts = finding.id.split("-")
            check_id = "-".join(parts[1:-1]) if len(parts) > 2 else ""
            if check_id not in _CROSSPASS_CATEGORIES:
                continue
            line_no = finding.line
            if taint_covered_lines and line_no and line_no not in taint_covered_lines:
                current = finding.pattern_confidence or 1.0
                finding.pattern_confidence = min(current, 0.20)
                finding.add_dimension("taint-cleared")

        # Drop findings whose confidence fell below the reporting threshold
        all_findings = [f for f in all_findings if (f.pattern_confidence or 1.0) >= 0.30]

        # Post-aggregation: enrich findings with taint paths (Source-to-Sink tracking)
        if taint_paths:
            for finding in all_findings:
                if finding.location:
                    self._enrich_finding_with_taint(finding, taint_paths)

            enriched = sum(1 for f in all_findings if f.machine_context is not None)
            if enriched:
                logger.info("machine_context_populated", count=enriched, total=len(all_findings))

        # Determine frame status
        status = self._determine_status(all_findings)

        # Calculate duration
        duration = time.perf_counter() - start_time

        logger.info(
            "security_frame_completed",
            file_path=code_file.path,
            status=status,
            total_findings=len(all_findings),
            duration=f"{duration:.2f}s",
        )

        # Build metadata with data flow analysis results
        metadata: dict[str, Any] = {
            "checks_executed": len(check_results),
            "checks_passed": sum(1 for r in check_results if r.passed),
            "checks_failed": sum(1 for r in check_results if not r.passed),
            "check_results": [r.to_json() for r in check_results],
        }

        # Add AST analysis results if available
        if ast_context:
            metadata["ast_analysis"] = {
                "dangerous_calls_found": len(ast_context.get("dangerous_calls", [])),
                "sql_queries_found": len(ast_context.get("sql_queries", [])),
                "input_sources_found": len(ast_context.get("input_sources", [])),
            }

        # Add taint analysis results
        if taint_paths:
            metadata["taint_analysis"] = {
                "paths_found": len(taint_paths),
                "unsanitized": len([p for p in taint_paths if not p.is_sanitized]),
                "paths": [p.to_json() for p in taint_paths[:10]],  # Top 10
            }

        # Add data flow analysis results if available
        if data_flow_context:
            metadata["data_flow_analysis"] = {
                "tainted_paths_found": len(data_flow_context.get("tainted_paths", [])),
                "blast_radius_files": len(data_flow_context.get("blast_radius", [])),
                "data_sources_traced": len(data_flow_context.get("data_sources", [])),
            }
            # Include tainted paths for visibility (high-risk data flows)
            if data_flow_context.get("tainted_paths"):
                metadata["tainted_paths"] = data_flow_context["tainted_paths"]

        return FrameResult(
            frame_id=self.frame_id,
            frame_name=self.name,
            status=status,
            duration=duration,
            issues_found=len(all_findings),
            is_blocker=self.is_blocker and status == "failed",
            findings=all_findings,
            metadata=metadata,
        )

    async def execute_batch_async(self, code_files: list[CodeFile]) -> list[FrameResult]:
        """
        Execute security checks on multiple files with BATCH PROCESSING.

        Runs the full analysis pipeline (pattern checks, AST extraction, taint
        analysis, data flow analysis) per file -- matching ``execute_async`` --
        then batches the LLM verification step for 80-90% LLM call reduction.

        Args:
            code_files: List of code files to validate

        Returns:
            List of FrameResult (one per file)
        """
        if not code_files:
            return []

        logger.info("security_batch_started", file_count=len(code_files))
        batch_start = time.perf_counter()

        # PHASE 1: Full per-file analysis (pattern + AST + taint + data flow)
        findings_map: dict[str, list[Finding]] = {}
        check_results_map: dict[str, list[CheckResult]] = {}
        ast_context_map: dict[str, dict[str, Any]] = {}
        taint_paths_map: dict[str, list] = {}
        data_flow_context_map: dict[str, dict[str, Any]] = {}

        _TAINT_SUPPORTED_LANGUAGES = {"python", "javascript", "typescript", "go", "java"}

        error_files: set[str] = set()
        for code_file in code_files:
            try:
                # Get enabled checks
                enabled_checks = self.checks.get_enabled(self.config)

                # STEP 1: Execute pattern checks (fast!)
                check_results: list[CheckResult] = []
                for check in enabled_checks:
                    try:
                        result = await check.execute_async(code_file, CheckContext())
                        check._annotate_findings(result.findings, CheckContext())
                        check_results.append(result)
                    except Exception as e:
                        logger.error("batch_check_failed", check=check.name, file=code_file.path, error=str(e))

                # STEP 2: Tree-sitter AST Analysis (structural vulnerability detection)
                ast_context: dict[str, Any] = {}
                try:
                    ast_context = await extract_ast_context(code_file)
                except Exception as e:
                    logger.debug("batch_ast_extraction_failed", file=code_file.path, error=str(e))
                ast_context_map[code_file.path] = ast_context

                # STEP 2.5: Taint analysis (prefer shared, fallback to inline)
                # In basic/fast mode: only use pre-computed taint paths (zero cost).
                # Inline taint analysis is expensive (~0.5s/file) — skip in fast mode.
                file_taint_paths: list = []
                if code_file.language in _TAINT_SUPPORTED_LANGUAGES:
                    file_taint_paths = []
                    if self._taint_paths and code_file.path in self._taint_paths:
                        # Pre-computed by pipeline (zero cost here)
                        file_taint_paths = self._taint_paths[code_file.path]
                    elif not getattr(self, "_use_llm", True):
                        # Fast/basic mode: skip expensive inline taint analysis
                        pass
                    else:
                        try:
                            from pathlib import Path as _Path

                            from ._internal.taint_analyzer import TaintAnalyzer
                            from ._internal.taint_catalog import TaintCatalog

                            taint_config = self.config.get("taint", {})
                            project_root = _Path.cwd()
                            catalog = TaintCatalog.load(project_root)
                            taint_analyzer = TaintAnalyzer(catalog=catalog, taint_config=taint_config)
                            file_taint_paths = taint_analyzer.analyze(code_file.content, code_file.language)
                        except Exception as e:
                            logger.debug("batch_taint_analysis_failed", file=code_file.path, error=str(e))

                    if file_taint_paths:
                        taint_result = self._convert_taint_paths_to_findings(file_taint_paths, code_file.path)
                        if taint_result:
                            check_results.append(taint_result)
                taint_paths_map[code_file.path] = file_taint_paths

                # STEP 3: Data Flow Analysis (taint tracking via LSP)
                # Skip in basic/fast mode — LSP is disabled and data flow is LLM-enrichment
                data_flow_context: dict[str, Any] = {}
                if check_results and getattr(self, "_use_llm", True):
                    try:
                        data_flow_context = await analyze_data_flow(code_file, check_results)
                    except Exception as e:
                        logger.debug("batch_data_flow_analysis_failed", file=code_file.path, error=str(e))
                data_flow_context_map[code_file.path] = data_flow_context

                check_results_map[code_file.path] = check_results

                # Convert to findings (pass taint context for MachineContext enrichment)
                all_findings = self._aggregate_findings(check_results)
                if file_taint_paths:
                    for f in all_findings:
                        if f.location:
                            self._enrich_finding_with_taint(f, file_taint_paths)
                findings_map[code_file.path] = all_findings
            except Exception as e:
                logger.error("batch_file_failed", file=code_file.path, error=str(e))
                error_files.add(code_file.path)
                findings_map[code_file.path] = []
                check_results_map[code_file.path] = []

        # PHASE 1.5: Independent LLM scan for files with NO deterministic findings.
        # Only calls the LLM analysis — skips re-running deterministic checks (already done in PHASE 1).
        # Findings are stored SEPARATELY to avoid PHASE 2 re-verification (which would reject LLM findings).
        _use_llm = getattr(self, "_use_llm", True)
        _independent_findings: dict[str, list[Finding]] = {}
        if _use_llm and hasattr(self, "llm_service") and self.llm_service:
            def _has_enough_deterministic(path: str) -> bool:
                """True if file has 3+ medium+ findings — LLM scan would add little value."""
                _SIGNIFICANT = {"medium", "high", "critical"}
                count = 0
                for f in findings_map.get(path, []):
                    sev = f.severity if hasattr(f, "severity") else (f.get("severity") if isinstance(f, dict) else "")
                    if str(sev).lower() in _SIGNIFICANT:
                        count += 1
                return count >= 3

            clean_files = [
                cf for cf in code_files
                if cf.path not in error_files and not _has_enough_deterministic(cf.path)
            ]
            if clean_files:
                logger.info("llm_independent_scan_start", file_count=len(clean_files))

                import asyncio as _aio

                _sem = _aio.Semaphore(3)  # Max 3 concurrent LLM calls

                async def _scan_one(cf: CodeFile) -> tuple[str, list[Finding]]:
                    async with _sem:
                        try:
                            # Send raw content — analyze_security_async owns truncation
                            response = await self.llm_service.analyze_security_async(
                                cf.content, cf.language, use_fast_tier=False,
                            )
                            logger.info("llm_independent_scan_response", file=cf.path, response_type=type(response).__name__, findings_count=len(response.get("findings", [])) if isinstance(response, dict) else -1)
                            if not response or not isinstance(response, dict):
                                logger.warning("llm_independent_scan_empty", file=cf.path, response=str(response)[:200])
                                return (cf.path, [])
                            findings = []
                            _MAX_FINDINGS_PER_FILE = 15
                            _path_hash = hex(hash(cf.path) & 0xFFFF)[2:]
                            _file_lines = cf.content.splitlines() if cf.content else []
                            _file_line_count = len(_file_lines)
                            for item in response.get("findings", []):
                                if len(findings) >= _MAX_FINDINGS_PER_FILE:
                                    logger.warning("llm_independent_cap_reached", file=cf.path, cap=_MAX_FINDINGS_PER_FILE)
                                    break
                                detail = item.get("detail", "")
                                if len(detail) < 10:
                                    continue  # Skip vague/hallucinated findings
                                # Line validation: reject out-of-bounds or blank-line findings
                                _ln = item.get("line_number", 1)
                                if isinstance(_ln, int) and _file_line_count > 0:
                                    if _ln < 1 or _ln > _file_line_count:
                                        logger.info("llm_finding_rejected_oob", file=cf.path, line=_ln, max_lines=_file_line_count)
                                        continue
                                    if not _file_lines[_ln - 1].strip():
                                        logger.info("llm_finding_rejected_blank", file=cf.path, line=_ln)
                                        continue
                                f = Finding(
                                    id=f"security-llm-independent-{_path_hash}-{len(findings)}",
                                    severity=min_severity(item.get("severity", "medium"), "high"),  # Cap at HIGH
                                    message=item.get("message", ""),
                                    location=f"{cf.path}:{item.get('line_number', 1)}",
                                    detail=detail,
                                    detection_source="llm_independent",
                                    is_blocker=False,
                                )
                                findings.append(f)
                            return (cf.path, findings)
                        except Exception as e:
                            logger.warning("llm_independent_scan_failed", file=cf.path, error=str(e))
                            return (cf.path, [])

                def min_severity(sev: str, cap: str) -> str:
                    _rank = {"low": 0, "medium": 1, "high": 2, "critical": 3}
                    return sev if _rank.get(sev, 1) <= _rank.get(cap, 2) else cap

                results = await _aio.gather(*[_scan_one(cf) for cf in clean_files])
                for path, findings in results:
                    if findings:
                        _independent_findings[path] = findings
                        logger.info("llm_independent_scan_found", file=path, findings=len(findings))

        # PHASE 2: Batch LLM Verification (deterministic findings ONLY — independent findings skip this)
        if _use_llm and hasattr(self, "llm_service") and self.llm_service:
            batch_ctx = self._build_batch_context()
            findings_map = await batch_verify_security_findings(
                findings_map, code_files, self.llm_service, semantic_context=batch_ctx
            )

        # Merge independent LLM findings AFTER PHASE 2 (they bypass verification)
        for path, indep_findings in _independent_findings.items():
            existing = findings_map.get(path, [])
            findings_map[path] = existing + indep_findings
            logger.info("llm_independent_merge", file=path, independent=len(indep_findings), total=len(findings_map[path]))

        # PHASE 3: Build Results
        results = []
        for code_file in code_files:
            findings = findings_map.get(code_file.path, [])
            check_results = check_results_map.get(code_file.path, [])

            status = "error" if code_file.path in error_files else self._determine_status(findings)

            metadata: dict[str, Any] = {
                "checks_executed": len(check_results),
                "checks_passed": sum(1 for r in check_results if r.passed),
                "checks_failed": sum(1 for r in check_results if not r.passed),
            }

            # Add AST analysis results if available
            file_ast = ast_context_map.get(code_file.path, {})
            if file_ast:
                metadata["ast_analysis"] = {
                    "dangerous_calls_found": len(file_ast.get("dangerous_calls", [])),
                    "sql_queries_found": len(file_ast.get("sql_queries", [])),
                    "input_sources_found": len(file_ast.get("input_sources", [])),
                }

            # Add taint analysis results
            file_taint = taint_paths_map.get(code_file.path, [])
            if file_taint:
                metadata["taint_analysis"] = {
                    "paths_found": len(file_taint),
                    "unsanitized": len([p for p in file_taint if not p.is_sanitized]),
                    "paths": [p.to_json() for p in file_taint[:10]],
                }

            # Add data flow analysis results if available
            file_data_flow = data_flow_context_map.get(code_file.path, {})
            if file_data_flow:
                metadata["data_flow_analysis"] = {
                    "tainted_paths_found": len(file_data_flow.get("tainted_paths", [])),
                    "blast_radius_files": len(file_data_flow.get("blast_radius", [])),
                    "data_sources_traced": len(file_data_flow.get("data_sources", [])),
                }
                if file_data_flow.get("tainted_paths"):
                    metadata["tainted_paths"] = file_data_flow["tainted_paths"]

            result = FrameResult(
                frame_id=self.frame_id,
                frame_name=self.name,
                status=status,
                duration=0.1,  # Placeholder, will be overridden
                issues_found=len(findings),
                is_blocker=self.is_blocker and status == "failed",
                findings=findings,
                metadata=metadata,
            )
            results.append(result)

        batch_duration = time.perf_counter() - batch_start
        logger.info(
            "security_batch_completed",
            file_count=len(code_files),
            total_findings=sum(len(f) for f in findings_map.values()),
            duration=f"{batch_duration:.2f}s",
        )

        return results

    def _build_batch_context(self) -> str:
        """Build compact project-level context for batch LLM verification."""
        parts: list[str] = []
        if hasattr(self, "project_intelligence") and self.project_intelligence:
            pi = self.project_intelligence
            if hasattr(pi, "detected_frameworks") and pi.detected_frameworks:
                parts.append(f"Framework: {', '.join(pi.detected_frameworks[:3])}")
            if hasattr(pi, "entry_points") and pi.entry_points:
                parts.append(f"Entry points: {', '.join(pi.entry_points[:3])}")
            if hasattr(pi, "auth_patterns") and pi.auth_patterns:
                parts.append(f"Auth: {', '.join(pi.auth_patterns[:2])}")
        return "\n".join(parts)

    def _convert_taint_paths_to_findings(self, taint_paths: list, file_path: str) -> CheckResult | None:
        """Convert unsanitized taint paths to a CheckResult with findings.

        Reads ``confidence_threshold`` from ``self.config["taint"]`` with validated
        defaults from ``TAINT_DEFAULTS``.  Findings whose confidence >= threshold
        get HIGH severity **and** ``is_blocker=True``.

        Semi-trusted sources (e.g. ``os.environ``, ``os.getenv``, ``process.env``)
        are server-controlled and therefore carry lower risk than sources directly
        controlled by end users (e.g. ``request.args``).  Findings from semi-trusted
        sources are capped at MEDIUM severity and are never marked as blockers,
        regardless of confidence.
        """
        from warden.validation.domain.check import CheckFinding, CheckSeverity

        from ._internal.taint_analyzer import validate_taint_config
        from ._internal.taint_catalog import TaintCatalog

        taint_config = validate_taint_config(self.config.get("taint"))
        threshold = taint_config["confidence_threshold"]

        # Build the flat set of semi-trusted source patterns from the catalog so
        # we only compute it once per call rather than inside the loop.
        try:
            from pathlib import Path as _Path

            project_root = _Path(file_path).parent
            while project_root != project_root.parent:
                if (project_root / ".warden").exists():
                    break
                project_root = project_root.parent
            catalog = TaintCatalog.load(project_root)
        except Exception:
            catalog = TaintCatalog.get_default()

        semi_trusted_patterns: set[str] = set()
        for patterns in catalog.semi_trusted_sources.values():
            semi_trusted_patterns.update(patterns)

        taint_findings: list[CheckFinding] = []
        for tp in taint_paths:
            if tp.is_sanitized:
                continue

            is_high_conf = tp.confidence >= threshold

            # Downgrade severity for server-controlled (semi-trusted) sources.
            # A source is semi-trusted when its name starts with or contains any
            # of the registered semi-trusted patterns (e.g. "os.environ.get" starts
            # with the pattern "os.environ").
            source_name = tp.source.name
            is_semi_trusted = any(
                source_name == pattern
                or source_name.startswith(pattern + ".")
                or source_name.startswith(pattern + "[")
                for pattern in semi_trusted_patterns
            )

            if is_semi_trusted:
                severity = CheckSeverity.MEDIUM
                is_blocker = False
            else:
                severity = CheckSeverity.HIGH if is_high_conf else CheckSeverity.MEDIUM
                is_blocker = is_high_conf

            taint_findings.append(
                CheckFinding(
                    check_id="taint-analysis",
                    check_name="Taint Analysis",
                    severity=severity,
                    message=(
                        f"Unsanitized data flow: {tp.source.name} (line {tp.source.line})"
                        f" -> {tp.sink.name} [{tp.sink_type}] (line {tp.sink.line})"
                    ),
                    location=f"{file_path}:{tp.sink.line}",
                    suggestion=self._build_taint_suggestion(tp),
                    code_snippet=None,
                    is_blocker=is_blocker,
                )
            )
        if not taint_findings:
            return None
        return CheckResult(
            check_id="taint-analysis",
            check_name="Source-to-Sink Taint Analysis",
            passed=False,
            findings=taint_findings,
        )

    @staticmethod
    def _build_taint_suggestion(tp: Any) -> str:
        """Build specific remediation for taint finding using KNOWN_SANITIZERS."""
        from warden.validation.frames.security._internal.taint_analyzer import KNOWN_SANITIZERS

        base = f"Sanitize the tainted value before passing to {tp.sink.name}."
        sink_type = getattr(tp, "sink_type", "")
        sanitizers = KNOWN_SANITIZERS.get(sink_type, set())
        if sanitizers:
            examples = ", ".join(f"`{s}`" for s in sorted(sanitizers)[:3])
            return f"{base}\n↳ Recommended: {examples}"
        return base

    def _aggregate_findings(
        self,
        check_results: list[CheckResult],
        taint_context: list | None = None,
    ) -> list[Finding]:
        """
        Aggregate findings from all check results.

        Args:
            check_results: Results from all executed checks
            taint_context: Optional taint paths for MachineContext enrichment.
                When provided, each finding is enriched via
                ``_enrich_finding_with_taint``.  Prefer injecting taint data
                via the ``TaintAware`` mixin; this parameter exists for
                backward compatibility with direct callers.

        Returns:
            List of Finding objects
        """
        findings: list[Finding] = []

        for check_result in check_results:
            for check_finding in check_result.findings:
                # Determine detection source from check_id.
                # "pattern" and "taint" are in _DETERMINISTIC_SOURCES (batch_processor.py)
                # and bypass LLM verification — only assign these to fully deterministic checks.
                _CHECK_SOURCE_MAP: dict[str, str] = {
                    "llm-security":       "llm",
                    "llm-security-check": "llm",
                    "taint-analysis":     "taint",
                    "phantom-package":    "pattern",
                    "hardcoded-password": "pattern",
                    "sql-injection":      "pattern",
                    "xss":                "pattern",
                    "secrets":            "pattern",
                    "weak-crypto":        "pattern",
                    "http-security":      "pattern",
                }
                check_id = check_finding.check_id
                detection_source: str | None = _CHECK_SOURCE_MAP.get(check_id, "llm")

                # Parse line number from location "file.py:42" or "file.py:42:3"
                line_no = 0
                if check_finding.location and ":" in check_finding.location:
                    try:
                        line_no = int(check_finding.location.rsplit(":", 1)[-1])
                    except ValueError:
                        pass

                # Convert CheckFinding to Frame-level Finding
                finding = Finding(
                    id=f"{self.frame_id}-{check_finding.check_id}-{len(findings)}",
                    severity=check_finding.severity.value,
                    message=f"[{check_finding.check_name}] {check_finding.message}",
                    location=check_finding.location,
                    line=line_no,
                    detail=check_finding.suggestion,
                    code=check_finding.code_snippet,
                    is_blocker=check_finding.is_blocker,
                    detection_source=detection_source,
                    pattern_confidence=getattr(check_finding, "pattern_confidence", None),
                    remediation=Remediation(
                        description=check_finding.suggestion or "",
                        code="",
                    ) if check_finding.suggestion else None,
                )

                # Populate explicitly tagged LLM context instances on creation
                if getattr(check_finding, "machine_context_raw", None):
                    mc_data = check_finding.machine_context_raw
                    finding.machine_context = MachineContext(
                        vulnerability_class=finding.id.split("-")[1] if "-" in finding.id else "unknown",
                        source=mc_data.get("source"),
                        sink=mc_data.get("sink"),
                        data_flow_path=mc_data.get("data_flow_path", []),
                    )

                findings.append(finding)

        # Enrich with taint data when provided directly (backward compat)
        if taint_context:
            for finding in findings:
                if finding.machine_context is None:
                    self._enrich_finding_with_taint(finding, taint_context)

        return findings

    @staticmethod
    def _enrich_finding_with_taint(finding: Finding, taint_paths: list) -> None:
        """Populate finding.machine_context from matching taint paths."""
        # Extract line number from finding location ("file.py:45" -> 45)
        line_num = finding.line
        if not line_num and ":" in finding.location:
            try:
                line_num = int(finding.location.rsplit(":", 1)[-1])
            except (ValueError, IndexError):
                return

        if not line_num:
            return

        # Find taint paths that cover this line (source or sink on/near this line)
        for tp in taint_paths:
            if not hasattr(tp, "source") or not hasattr(tp, "sink"):
                continue
            # Match if finding line is near source or sink (within 3 lines)
            source_match = abs(tp.source.line - line_num) <= 3
            sink_match = abs(tp.sink.line - line_num) <= 3
            if source_match or sink_match:
                vuln_class = "unknown"
                finding_id = finding.id
                if "-" in finding_id:
                    parts = finding_id.split("-")
                    # e.g. "security-sql-injection-0" -> "sql-injection"
                    if len(parts) >= 3:
                        vuln_class = "-".join(parts[1:-1])

                finding.machine_context = MachineContext(
                    vulnerability_class=vuln_class,
                    source=f"{tp.source.name} (line {tp.source.line})",
                    sink=f"{tp.sink.name} (line {tp.sink.line})",
                    sink_type=tp.sink.sink_type if hasattr(tp.sink, "sink_type") else None,
                    data_flow_path=[tp.source.name] + getattr(tp, "transformations", []) + [tp.sink.name],
                    sanitizers_applied=list(tp.sanitizers) if tp.sanitizers else [],
                )
                break  # Use first matching taint path

    def _determine_status(self, findings: list[Finding]) -> str:
        """
        Determine frame status based on findings.

        Args:
            findings: All findings from checks

        Returns:
            Status: 'passed', 'warning', or 'failed'
        """
        if not findings:
            return "passed"

        # Check for explicit blockers
        if any(f.is_blocker for f in findings):
            return "failed"

        # Count critical and high severity findings
        critical_count = sum(1 for f in findings if f.severity == "critical")
        high_count = sum(1 for f in findings if f.severity == "high")

        if critical_count > 0:
            return "failed"  # Critical issues = blocker
        elif high_count > 0:
            return "warning"  # High severity = warning
        else:
            return "passed"  # Only medium/low = passed

    def register_check(self, check: ValidationCheck) -> None:
        """
        Programmatically register a custom check.

        Args:
            check: ValidationCheck instance to register

        Example:
            >>> from my_checks import MyCustomCheck
            >>> security_frame = SecurityFrame()
            >>> security_frame.register_check(MyCustomCheck())
        """
        self.checks.register(check)
        logger.info(
            "check_registered_programmatically",
            frame=self.name,
            check=check.name,
        )
