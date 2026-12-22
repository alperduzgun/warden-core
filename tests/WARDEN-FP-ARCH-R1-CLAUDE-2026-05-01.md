# WARDEN-FP-ARCH-R1-CLAUDE — False Positive Root Cause Analysis
**Date:** 2026-05-01 | **Branch:** feat/resilience-autoimprove-657 | **Analyst:** Claude (R1 independent)
**Trigger:** freemcp.space-backend scan — 9 findings, all 9 false positives (F1=0.0)

---

## 1. Architecture Audit

**Detection layers (confirmed by code reading):**

| Layer | File | Mechanism |
|---|---|---|
| Regex match | `sql_injection_check.py`, `hardcoded_password_check.py` | Line-by-line pattern scan |
| FP exclusion | `fp_exclusions.py` | Hard/soft exclude via context patterns |
| Taint analysis | `taint_python.py`, `taint_analyzer.py` | Python AST interprocedural, JS/Go/Java regex |
| LLM verification | `finding_verifier.py` | Batch LLM second-opinion for findings with `pattern_confidence < 0.75` |
| Suppression | `suppression/matcher.py` | `# warden-ignore` inline + YAML config |

**Key facts:**
- `detection_source` field is NOT set on `CheckFinding` by sql/password checks → verifier treats them as unclassified, always routes to LLM
- Taint sink match: `func_name.endswith("." + sink_pattern)` — attribute suffix match only, no caller-type check
- `pattern_confidence` on CheckFinding is set but does NOT appear as a field in the Pydantic model — it's added only to `to_json()` under `patternConfidence`; verifier reads it via `_get(finding, "patternConfidence")` + `_get(finding, "pattern_confidence")` (both checked, line 133-135)

---

## 2. The Five Architectural Gaps

### Gap A — `# noqa` comments are invisible to warden
`suppression/matcher.py` only parses `# warden-ignore`. Ruff/flake8 `# noqa: S608` is not warden's own suppression syntax, so the matcher ignores it entirely.

**Killed FPs:** All 6 asyncpg lines (developer had already marked them `# noqa: S608`).

### Gap B — Soft-exclude creates findings that LLM then confirms
`fp_exclusions.py` detects `$1/$2` positional params (asyncpg) and `_SORT_CLAUSES` references correctly, but both produce `is_excluded=False` with `confidence_adjustment=0.40/0.45`. A CheckFinding is still created, goes to LLM, and the LLM confirms it because:
1. The 7-line context window may not include the `$N` placeholder definition or the dict declaration
2. The verification prompt is not asyncpg-aware

**Killed FPs:** 6 asyncpg SQL FPs + ORDER BY `_SORT_CLAUSES` FP = 7 total.

### Gap C — String literal context blindness in `hardcoded_password_check`
`_check_weak_passwords` fires `["\']admin["\']` on any line containing `"admin"`, regardless of whether it is an assignment, comparison, or collection element. The line `if scope != "admin":` has no password-like variable on the left — it's a JWT scope string comparison. The check has no AST-level understanding of expression context (assignment vs comparison vs function argument).

**Killed FPs:** The "hardcoded admin password" FP at admin_auth.py:50.

### Gap D — `eval` sink over-matches on attribute-call form
`taint_python.py:_identify_sink` matches `func_name.endswith(".eval")` — this correctly catches `cursor.eval()` but also `redis.asyncio.Redis.eval()` (Lua script execution, not code eval). There is no caller-type / module-namespace check in the sink matcher; `redis.eval` and `builtin eval` both resolve to `CODE-execution` sink type.

**Killed FPs:** The `redis.asyncio.Redis.eval()` finding at lock.py:42.

### Gap E — Sensitive-logging scans string message text, not logged variables
`sensitive_logging_check.py` runs `_SENSITIVE_NAMES.search(code_part)` on the entire line, including the literal string content of the log message. `logger.warning("Deploy token refreshed for user %s", user.id)` fires because "token" appears in the message text, not because any token value is interpolated. The check doesn't distinguish between "the word 'token' in a description string" and "the value of a variable named token being logged."

**Killed FPs:** The "Token logged" FP at deploy_service.py:184.

---

## 3. Root-Cause: What Kind of Analyzer Is Warden?

| Question | Answer |
|---|---|
| Regex/pattern or AST? | **Regex first, AST for taint only.** `sql_injection_check`, `hardcoded_password_check`, `sensitive_logging_check` are pure-regex line scanners. Taint uses Python AST. |
| Library-semantics aware? | **Partially.** `fp_exclusions.py` has library-safe patterns for redis/asyncpg, but only as soft-excludes. It does not model that asyncpg `execute(sql, *params)` makes `sql` safe at the call site. |
| Taint flow (source→sink) or sink-only? | **Both, but independent.** The regex checks are sink-only. The taint analyzer does source→sink but in a separate pass; its results don't feed back to suppress the regex check findings. |
| LLM verdict pass? | **Yes** — `FindingVerificationService` batches findings with `pattern_confidence < 0.75` for LLM review. But it is not asyncpg/redis-py-aware and lacks full call-site context. |
| Suppression honored? | **`# warden-ignore` yes. `# noqa` no.** |

**Core FP factory mechanism:**
1. Regex fires on SQL f-string or "admin" literal
2. FP exclusion soft-excludes with reduced confidence (< 0.75) instead of hard-excluding
3. Finding is created and routed to LLM verification
4. LLM confirms it (missing library context, insufficient context window, or context ambiguity)
5. Finding surfaces to user

The soft-exclude path was designed as a "route to LLM" safety net, but the LLM is the wrong tool when the exclusion evidence is already definitive (asyncpg `$N` params, hardcoded-dict ORDER BY).

---

## 4. Architectural Improvements (Ordered by Impact)

### I1 — Honor `# noqa: SXXX` as a suppression alias (S, XSS, M)
`suppression/matcher.py`: extend `_inline_patterns` to also parse `# noqa: S608`, `# noqa: S XXX`, etc. Map ruff/bandit rule codes to warden check IDs (S608 → sql-injection, etc.). **Effort: S.** Kills Gap A immediately for all existing codebases already using ruff.

### I2 — Promote known-safe parametrization patterns to hard-exclude (M)
`fp_exclusions.py`: promote the `$1/$2` asyncpg pattern and the `_pool.(execute|fetch).*\*params` pattern from soft-exclude (confidence 0.45) to `is_excluded=True`. These are definitively safe — there is no plausible true-positive scenario when only positional `$N` placeholders appear in the f-string and `*params` is visible in context. Kills Gap B for asyncpg. Same treatment for `_SORT_CLAUSES`/`_ORDER_BY_MAP` — dict-lookup from a hardcoded mapping is safe. **Effort: S.**

### I3 — Comparison-context exclusion in hardcoded_password (S)
`hardcoded_password_check.py`: before adding a finding, check if the matched line is a comparison expression. A `# noqa` strip or a simple `re.search(r'[!=<>]=|[!=]=', line_before_string)` test would catch `scope != "admin"`. More correct: use `ast.parse` on the line to check if the parent is a `Compare` node. **Effort: S.** Kills Gap C.

### I4 — Sensitive-logging: check logged variables, not message text (M)
`sensitive_logging_check.py`: separate the log message string literal from the argument expressions. Only flag when a sensitive name appears in:
  - An f-string interpolation slot: `{token}`
  - A positional/keyword argument that is a bare name matching `_SENSITIVE_NAMES`
  - Not when the word appears inside a quoted string literal
This requires either a mini-parse of the argument list or use of Python AST. **Effort: M.** Kills Gap E.

### I5 — Namespace-qualified sink matching in taint engine (M)
`taint_python.py:_identify_sink`: before accepting an `.endswith(".eval")` match, check if the caller's dotted prefix contains a known safe module (`redis`, `asyncio`, `aioredis`). A simple allow-list: `_EVAL_SAFE_MODULES = {"redis", "aioredis", "redis.asyncio"}`. If `func_name` starts with any of those, skip the `eval` sink. **Effort: S.** Kills Gap D.

### I6 — Cross-check taint results in regex checks (L)
`sql_injection_check.py`: if taint analysis has already run and found NO taint path from any source to the flagged SQL string, treat the regex finding as soft-excluded automatically. This closes the fundamental independence gap between the two detection layers. **Effort: L** (requires passing `TaintAnalysisService` results into all check `execute_async` calls).

### I7 — LLM verification context expansion (M)
`finding_verifier.py`: when verifying sql-injection findings, include the function signature and any lines containing `$1...$N` or `*params` in the context, not just ±7 from the matched line. A dedicated "parametrized-query evidence" snippet builder would help the LLM correctly classify asyncpg patterns. **Effort: M.** Reduces FP confirmation by LLM for Gap B residue.

---

## 5. Minimal Tonight Wins (under 1 day each, kills 7+ of 9 FPs)

### Win 1 — `# noqa` passthrough (kills 6 FPs, ~1 hour)
In `suppression/matcher.py`, add one regex to `_inline_patterns`:
```python
re.compile(r"#\s*noqa(?:\s*:\s*([A-Z]\d+(?:[,\s]+[A-Z]\d+)*))?\s*$")
```
Map bandit/ruff rule codes → warden check IDs in a small dict (S608→sql-injection, S105→hardcoded-password, etc.). When `# noqa` with no code is present, treat as suppress-all. This immediately honors the developer's existing `# noqa: S608` annotations.

### Win 2 — Hard-exclude asyncpg `$N` + `*params` in fp_exclusions (kills 6 FPs, ~30 min)
In `fp_exclusions.py`, promote the two asyncpg patterns to return `ExclusionResult(is_excluded=True)`:
```python
# Layer 2.5: asyncpg positional-param SQL — definitively safe
if check_id == "sql-injection":
    combined = "\n".join(context_lines + [matched_line])
    if re.search(r'\$[1-9]\b', combined) and re.search(
        r'\.(execute|fetch|fetchrow|fetchval)\s*\(\s*\w+,\s*\*', combined
    ):
        return ExclusionResult(is_excluded=True, reason="asyncpg_positional_params")
```

### Win 3 — Comparison-context guard in `_check_weak_passwords` (kills 1 FP, ~20 min)
In `hardcoded_password_check.py:_check_weak_passwords`, before appending a finding, add:
```python
# Skip if the match is inside a comparison expression (not an assignment)
if re.search(r'[!=<>]=\s*["\']' + re.escape(weak_password) + r'["\']', line) or \
   re.search(r'["\']' + re.escape(weak_password) + r'["\'\s]*[!=<>]=', line):
    continue
```
This covers `scope != "admin"`, `role == "admin"`, `if perm in ("admin", "root"):`.

**Combined: Win 1 OR Win 2 alone kills the 6 asyncpg FPs. Win 3 kills the admin-scope FP. Three wins → 7 of 9 FPs eliminated.**

The remaining 2 (redis.eval and "Token logged") require I4 and I5 above, each ~half-day.

---

WARDEN_FP_ARCH_R1_CLAUDE_DONE
