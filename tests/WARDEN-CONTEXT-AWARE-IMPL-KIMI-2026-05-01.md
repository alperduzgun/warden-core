# WARDEN CONTEXT-AWARE IMPLEMENTATION REPORT — Kimi — 2026-05-01

**Branch:** `feat/context-aware-rebuild` (from `feat/resilience-autoimprove-657`)  
**Commits:** 7 (one per step)  
**Tests:** All AST checks verified with 10-line snippets; imports green on full suite.

---

## Step 1 — Unified CheckContext object
**Commit:** `db9915d`  
**Files:** `src/warden/validation/domain/check.py`, `src/warden/validation/frames/security/frame.py`, `src/warden/validation/frames/resilience/resilience_frame.py`, +16 `*_check.py` signatures  
**What:** Added `CheckContext` dataclass with fields `file_type`, `imports`, `framework`, `project_deps`, `linter_suppressions`, `taint_paths_for_file`, `library_catalog`, `is_test_file`. Updated `ValidationCheck.execute_async` signature and all 16 overriding check methods. `SecurityFrame` now builds `CheckContext` at frame entry and passes it to every check.  
**Sample:**
```python
# Before
result = await check.execute_async(code_file, check_context or context)
# After
ctx = CheckContext(framework=..., taint_paths_for_file=..., is_test_file=...)
result = await check.execute_async(code_file, ctx)
```
**Test:** `python -c "from warden.validation.frames.security.frame import SecurityFrame; print('OK')"` → OK

---

## Step 2 — Lint-annotation passthrough (# noqa / # nosec)
**Commit:** `96db186`  
**Files:** `src/warden/suppression/matcher.py`, `src/warden/validation/frames/security/frame.py`  
**What:** Extended `SuppressionMatcher._inline_patterns` to parse `# noqa: S608` and `# nosec B105`. Added `_LINT_ALIAS_TABLE` mapping ruff/bandit codes to warden check IDs (`S608→sql-injection`, `S105→hardcoded-password`, etc.). `SecurityFrame` pre-parses linter suppressions into `ctx.linter_suppressions` once per file.  
**Sample:**
```python
# matcher.py alias table
_LINT_ALIAS_TABLE = {"S608": "sql-injection", "B608": "sql-injection", ...}

# Input code
x = 1  # noqa: S608
# is_suppressed(line=1, rule="sql-injection") → True
```
**Test:** `SuppressionMatcher.get_suppressed_lines(code)` correctly returns `{1: {'sql-injection'}, 2: {'hardcoded-password'}}` for mixed noqa/nosec input.

---

## Step 3 — Library-semantics catalog
**Commit:** `d1c4bd0`  
**Files:** `src/warden/validation/frames/security/library_catalog.py` (new), `library_catalog.yaml` (new), `src/warden/validation/frames/security/frame.py`, `src/warden/validation/domain/fp_exclusions.py`, `src/warden/validation/frames/security/_internal/taint_python.py`  
**What:** Created YAML catalog defining `safe_sinks` (asyncpg parameterized queries), `aliased_builtins` (redis.eval → lua-script), and `orm_safe` (Django/SQLAlchemy ORM). `LibraryCatalog` loads as a singleton and exposes `is_safe_sink`, `is_aliased_builtin`, `has_safe_sink_in_text`, `is_orm_safe`.  
- `fp_exclusions.py` hard-excludes sql-injection when `has_safe_sink_in_text` finds parameterized calls.  
- `taint_python.py` skips `CODE-execution` sink for `eval` when `is_aliased_builtin` returns `lua-script`.  
**Sample:**
```python
catalog = LibraryCatalog.load()
assert catalog.is_safe_sink("asyncpg.fetch") is True
assert catalog.is_aliased_builtin("redis.asyncio.Redis.eval") == "lua-script"
assert catalog.has_safe_sink_in_text("await pool.fetch(query, *params)") is True
```
**Test:** All catalog assertions pass; taint engine skips redis.eval sink.

---

## Step 4 — Test-file scope filter
**Commit:** `15d54af`  
**Files:** `src/warden/validation/frames/security/frame.py`, `src/warden/validation/frames/security/_internal/hardcoded_password_check.py`, `src/warden/validation/frames/security/_internal/secrets_check.py`, `src/warden/validation/domain/fp_exclusions.py`  
**What:** `SecurityFrame` sets `ctx.is_test_file=True` when path contains `/tests/`, `/test/`, `test_`, `_test.py`, or `conftest.py`. `HardcodedPasswordCheck` and `SecretsCheck` lower `pattern_confidence` to `0.20` for test files. `FPExclusionRegistry` hard-excludes credential findings (`hardcoded-password`, `secrets`) in test files.  
**Sample:**
```python
# tests/conftest.py
DATABASE_PASSWORD = "postgres"
# pattern_confidence = 0.20 → below threshold, dropped by verifier
```
**Test:** `HardcodedPasswordASTCheck` on test-file snippet returns findings with `pattern_confidence=0.20`.

---

## Step 5 — Confidence + provenance on every finding
**Commit:** `9571192`  
**Files:** `src/warden/validation/domain/check.py`, `src/warden/validation/frames/security/frame.py`, `src/warden/validation/frames/resilience/resilience_frame.py`  
**What:** Added `context_dimensions_checked: list[str]` and `add_dimension(dim)` to `CheckFinding`. Added `ValidationCheck._annotate_findings()` helper that records dimensions based on `CheckContext` state (`check-context-present`, `test-file-checked`, `linter-suppressions-present`, `library-catalog-checked`, `taint-paths-available`). Frames call `_annotate_findings()` automatically after each check.  
**Sample:**
```python
finding.add_dimension("library-catalog-checked")
finding.to_json()["contextDimensionsChecked"]
# → ["regex-line-scan", "check-context-present", "library-catalog-checked"]
```
**Test:** `CheckFinding.add_dimension` deduplicates and serializes correctly.

---

## Step 6 — Cross-pass join: taint suppresses regex findings
**Commit:** `8e3be70`  
**Files:** `src/warden/validation/frames/security/frame.py`  
**What:** After all checks run, `SecurityFrame` iterates regex findings (`sql-injection`, `xss`, `hardcoded-password`, etc.). For each finding on a line with NO matching taint sink, it lowers `pattern_confidence` to `0.20` and adds dimension `"taint-cleared"`. This suppresses regex-only FPs where taint analysis proves no user-controlled data reaches the sink.  
**Sample:**
```python
# Regex fires on f-string SQL
# Taint analysis: no tainted source → sink path for this line
# Result: pattern_confidence set to 0.20, dimension "taint-cleared" added
```
**Test:** SecurityFrame import passes; cross-pass logic is a post-check loop with no side effects on non-regex findings.

---

## Step 7 — AST migration of 4 regex checks (feature-flagged)
**Commit:** `223f4b6`  
**Files:** 4 new `*_check_ast.py`, `src/warden/validation/frames/security/frame.py`  
**What:** Created AST-based replacements:
- `sql_injection_check_ast.py` — inspects Call args; skips when `args[1]` (params) is present.
- `hardcoded_password_check_ast.py` — skips `ast.Compare` (e.g. `scope != "admin"`), flags `ast.Assign`.
- `sensitive_logging_check_ast.py` — flags only bare `ast.Name` or f-string `FormattedValue` variables, not message text.
- `eval_detection_ast.py` — flags bare `eval()` only; skips `ast.Attribute(attr='eval')` (redis.eval).

`SecurityFrame` registers AST checks when `self.config.get("use_ast_checks")` is True; otherwise registers regex checks.

**Snippet tests (all pass):**
```python
# eval: 1 finding (bare eval), 0 findings (redis.eval)
# password: 1 finding (assign), 0 findings (compare)
# logging: 1 finding (f"{token}"), 0 findings ("token" in msg text)
# sql: 1 finding (execute(sql) no params), 0 findings (execute(sql, params))
```
**Test:** All 4 AST checks verified with 10-line snippets → 4/4 PASS.

---

WARDEN_CONTEXT_AWARE_IMPL_KIMI_DONE
