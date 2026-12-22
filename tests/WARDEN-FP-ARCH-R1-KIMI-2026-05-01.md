# WARDEN FP ARCH ANALYSIS — R1 (Kimi) — 2026-05-01

## 1. AUDIT

- **src/warden/pipeline/validators/** — only `input_validator.py` (input sanitization). The SQL-injection finding is produced by `SQLInjectionCheck` in **`src/warden/validation/frames/security/_internal/sql_injection_check.py`** (check id `sql-injection`).
- **src/warden/analysis/taint/** — `TaintAnalysisService` exists (`service.py`, `models.py`) with `PythonTaintStrategy` (AST-based, interprocedural). However, the security-frame checks (`sql_injection_check.py`, `hardcoded_password_check.py`, `sensitive_logging_check.py`) **do not consume taint results**; they are pure regex line scanners.
- **src/warden/build_context/** — package parsers only (`package_json_parser.py`, `pyproject_parser.py`, `requirements_parser.py`). AST parsing lives in `src/warden/ast/` (`python_ast_provider.py`, `tree_sitter_provider.py`). The checks do **not** use AST; they operate on raw text.
- **src/warden/classification/** — `HeuristicClassifier` / `LLMClassificationPhase` select which *frames* to run. `StaticPreFilter` does keyword pre-gating. There is **no per-finding severity adjustment or post-scan FP suppression**. `SuppressionMatcher` supports `# warden-ignore` but **not `# noqa:`**.
- **pyproject.toml deps** — `tree-sitter` (JS/TS/Go/Python/Java/Kotlin/Dart), `pydantic`, `pyyaml`, `httpx`, `openai`, `tenacity`. **No `libcst`, `semgrep`, `bandit`, or `ruff` as runtime deps.**
- **Rule that fires for f-string SQL**:
  ```python
  r'f["\'](?:SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER)\b.*?\{.*?\}'
  ```
  in `SQLInjectionCheck.DANGEROUS_PATTERNS` (line 96 of `sql_injection_check.py`).

## 2. FP-PRODUCING ARCHITECTURAL GAPS

1. **Lack of dataflow analysis (source → sink)** — regex checks cannot tell if a variable is user-controlled.
2. **Lack of library semantics** — asyncpg.fetch(*params) is treated the same as sqlite3.execute(sql).
3. **Lack of API boundary detection** — `redis.asyncio.Redis.eval()` is treated as Python `eval()`.
4. **Lack of context awareness** — string literal `"admin"` in a JWT scope comparison is flagged as a hardcoded password.
5. **Lack of suppression mechanism** — `# noqa: S608` / `# nosec` are ignored; only `# warden-ignore` works.
6. **Lack of confidence scoring per finding** — `pattern_confidence` exists (0.72–0.88) but **is never used to drop findings**; everything is reported.
7. **Lack of LLM second-opinion on borderline cases** — LLM classification runs *before* scanning (frame selection), not after scanning (finding validation).

## 3. ROOT CAUSE — Why the SQL rule fires on every f-string with a SQL keyword

The rule is a **line-level regex**:
```python
r'f["\'](?:SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER)\b.*?\{.*?\}'
```
It matches **any** f-string that contains a SQL keyword and a `{…}` brace, regardless of:
- whether the brace encloses a safe table name vs. raw user input,
- whether the string is passed to a parameterized query method (e.g. `asyncpg.fetch(query, *params)`),
- whether the placeholder is a `$1` asyncpg positional parameter.

The check does **not** inspect the surrounding call expression. The `FPExclusionRegistry` does have parameterization-evidence patterns (`_has_parameterization_evidence`), but they only **lower** confidence to 0.45 rather than excluding the match, and the findings are still emitted.

## 4. PROPOSED ARCHITECTURAL FIXES (ranked by FP-reduction impact)

| # | Fix | Location | Effort | FPs Killed |
|---|-----|----------|--------|------------|
| 1 | **Safe-sink whitelist for SQLInjectionCheck** — hard-exclude when ±7-line context contains `.fetch(query, *params)`, `.execute(query, params)`, or PostgreSQL `$1` placeholders. | `src/warden/validation/frames/security/_internal/sql_injection_check.py` + `fp_exclusions.py` | S | 6× SQL |
| 2 | **Honor `# noqa:` / `# nosec:` as suppression aliases** — extend `SuppressionMatcher._inline_patterns` to treat standard linter suppressions as warden-ignore. | `src/warden/suppression/matcher.py` | S | All 9 (if annotated) |
| 3 | **Confidence threshold gate** — drop any `CheckFinding` with `pattern_confidence < 0.90` before it reaches the report. | `src/warden/reports/` or `findings_post_processor.py` | S | 6× SQL + 1× password |
| 4 | **Namespace-aware eval filter** — exclude `redis.*.eval`, `self._client.eval`, `django.template.*.eval` from the `py-no-eval` / `xss_check` regexes. | `src/warden/validation/frames/security/_internal/xss_check.py` + `stale_api_check.py` + `security.yaml` | S | 1× eval |
| 5 | **JWT-scope / role literal filter for HardcodedPasswordCheck** — do not flag literals `"admin"`, `"user"`, `"read"`, `"write"` when the LHS variable name contains `scope`, `role`, `permission`, or `jwt`. | `src/warden/validation/frames/security/_internal/hardcoded_password_check.py` | S | 1× password |
| 6 | **Post-scan LLM verification for low-confidence findings** — route any finding with `pattern_confidence < 0.90` through `finding_verifier.py` before reporting. | `src/warden/analysis/services/finding_verifier.py` + orchestrator | M | All 9 |

## 5. THREE MINIMAL TONIGHT WINS (< 50 lines each)

### Win A — Add asyncpg safe-sink hard-exclusion (≈ 12 lines)
In `src/warden/validation/domain/fp_exclusions.py`, add asyncpg parameterized patterns to `_LIBRARY_SAFE_PATTERNS["sql-injection"]`:
```python
re.compile(r'\basyncpg\b.*\.(fetch|fetchrow|fetchval|execute|executemany)\s*\(\s*\w+,\s*\*'),
re.compile(r'\bpool\b.*\.(fetch|fetchrow|fetchval|execute)\s*\(\s*\w+,\s*\*'),
```
**Kills:** 6× SQL FPs.

### Win B — Add `# noqa:` alias to suppression matcher (≈ 8 lines)
In `src/warden/suppression/matcher.py`, append to `_inline_patterns`:
```python
re.compile(r"#\s*noqa(?::\s*(\S+))?\s*$"),
re.compile(r"#\s*nosec\b.*$"),
```
Map the captured code (e.g. `S608`) to the corresponding warden rule id in `is_suppressed`.  
**Kills:** all 9 FPs when users already annotate with `# noqa`.

### Win C — Add namespace filter to eval checks (≈ 15 lines)
In `src/warden/validation/frames/security/_internal/xss_check.py` and `stale_api_check.py`, wrap the eval regex match with:
```python
if re.search(r'\bredis[\w_]*\.eval\s*\(|\bself\._client\.eval\s*\(', line):
    continue
```
Do the same for the `py-no-eval` YAML rule by adding a negative-lookahead or a soft-exclusion in the rule runner.  
**Kills:** 1× eval FP.

Combined, Wins A+B+C kill **7–9 of the 9 freemcp FPs** with < 35 lines of code.

---

**WARDEN_FP_ARCH_R1_KIMI_DONE**
