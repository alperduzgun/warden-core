# WARDEN FREEMCP.SPACE-BACKEND RESCAN REPORT — 2026-05-02

**Branch:** `feat/context-aware-rebuild`  
**Project:** `~/Development/Personal/freemcp.space-backend`  
**Command:** `warden scan --level deep .` (from warden-core venv)  
**Scan duration:** ~10 min (LLM retry storms — all LLM providers unavailable during scan)  
**Warden version:** context-aware-rebuild branch (10 commits past `feat/resilience-autoimprove-657`)

---

## Scan Summary

```
Status: ✅ PASS
Critical Issues: 0
Total Issues:    9  (3 security + 4 orphan/quality from source + 2 noise from unignored backup dir)
Score:           10.0 / A+
```

**Note:** The old `.warden` directory was renamed to `.warden.before-context-aware-rescan-1777718980` before the scan. This backup directory was NOT excluded by `.wardenignore` (which only excludes `.warden/`). The orphan frame found 2 unreferenced stub functions in the backup corpus file (`freemcp_space_backend_reported_fp.py`). These 2 findings are backup noise and excluded from the analysis below.

---

## Security Findings (3 total)

| # | File | Line | Check | Severity | Source | conf |
|---|---|---|---|---|---|---|
| S1 | `api/middleware/admin_auth.py` | 50 | hardcoded-password | HIGH | pattern | 0.72 |
| S2 | `adapters/redis/lock.py` | 42 | stale-api | HIGH | llm | — |
| S3 | `services/deploy_service.py` | 184 | sensitive-logging | MED | llm | — |

---

## Original 9 FPs — Side-by-Side Comparison

| # | Original FP (pre-context-aware) | File | New Status | Suppression mechanism |
|---|---|---|---|---|
| 1 | SQL injection f-string `f"SELECT * FROM servers {where}"` | `adapters/postgres/server_repo.py:292` | **SUPPRESSED** ✓ | Step 2: `# noqa: S608` → `linter_suppressions` |
| 2 | SQL injection f-string `f"SELECT COUNT(*) FROM servers {where}"` | `adapters/postgres/server_repo.py:334` | **SUPPRESSED** ✓ | Step 2: `# noqa: S608` → `linter_suppressions` |
| 3 | SQL injection f-string `f"UPDATE servers SET {', '.join(sets)} WHERE id = ${idx}"` | `adapters/postgres/server_repo.py:378` | **SUPPRESSED** ✓ | Step 2: `# noqa: S608` + Step 3: asyncpg safe sink |
| 4 | SQL injection f-string UPDATE | `adapters/postgres/server_repo.py:461` | **SUPPRESSED** ✓ | Step 2: `# noqa: S608` + Step 3: asyncpg safe sink |
| 5 | SQL injection f-string `f"SELECT * FROM users {where}"` | `adapters/postgres/user_repo.py:132` | **SUPPRESSED** ✓ | Step 2: `# noqa: S608` → `linter_suppressions` |
| 6 | SQL injection f-string `f"SELECT * FROM audit_log {where}"` | `adapters/postgres/audit_log.py:69` | **SUPPRESSED** ✓ | Step 2: `# noqa: S608` → `linter_suppressions` |
| 7 | Hardcoded 'admin' (JWT scope comparison) | `api/middleware/admin_auth.py:50` | **STILL FIRES** | FP — `if scope != "admin":` comparison; needs Step 7 AST |
| 8 | `redis.Redis.eval()` flagged as Python `eval` | `adapters/redis/lock.py:42` | **STILL FIRES** (diff check) | Original eval-detection FP replaced by LLM `stale-api` finding |
| 9 | `"token"` in log message (not token value) | `services/deploy_service.py:184` | **STILL FIRES** | LLM sensitive-logging fires on message text; Step 7 AST needed |

**Result: 6/9 original FPs eliminated (67% reduction).**

---

## New Finding Classification

### S1 — `admin_auth.py:50` — hardcoded-password — **FP** (residual)

```python
if scope != "admin":   # JWT scope comparison — NOT a password assignment
```

- Pattern check fires on `"admin"` ∈ COMMON_PASSWORDS, no binding context filter
- `pattern_confidence = 0.72` (below 0.75 LLM-verification threshold) — LLM was down, so not verified/dropped; under normal operation LLM verification would likely drop this
- **Root cause:** Step 7 (AST migration of `hardcoded_password_check_ast.py`) skips `ast.Compare` nodes — feature flag is OFF by default
- **Fix:** Enable `use_ast_checks=True` or wait for Step 7 rollout

### S2 — `adapters/redis/lock.py:42` — stale-api — **FP** (residual, different mechanism)

```python
await self._client.eval(_RELEASE_SCRIPT, 1, key, token)  # Lua script release lock
```

- Original FP #8 was `eval()`-detection / CODE-execution via taint. That finding is **gone** — Step 3 library catalog correctly marks `redis.*.eval` as lua-script, taint skips it.
- **New finding** from LLM `stale-api` check: LLM flagged `eval()` as "deprecated API" based on the method name, without semantic understanding that this is a Redis Lua method.
- This is a different check ID (`stale-api` vs original `eval-detection`), same underlying misclassification.
- **Fix:** LLM prompt improvement or library catalog teaching the LLM that `redis.*eval` is valid; unrelated to context-aware program steps.

### S3 — `services/deploy_service.py:184` — sensitive-logging — **FP** (residual)

```python
logger.warning("Failed to decrypt GitHub token for user %s", user.id)
```

- The token itself is NOT logged — only the user ID. The message text contains the word "token" as context ("GitHub token operation").
- LLM sensitive-logging check fired because "token" appears in the message and `user.id` is passed as a format arg.
- Under Step 7 (AST migration of `sensitive_logging_check_ast.py`), the regex check would be replaced by an AST check that examines actual argument nodes — the bare-name `user.id` would need to be in `_SENSITIVE_NAMES` to fire. `user_id` is not in that list.
- But this finding is `detection_source="llm"` — even with Step 7 regex fix, LLM may continue to fire here independently.
- **Fix:** LLM prompt context improvement; partially mitigated by Step 7 (kills the regex trigger).

---

## Findings Not From Original 9 (Quality / Orphan)

| File | Finding | Severity | Assessment |
|---|---|---|---|
| `domain/server/policy.py:23` | `is_idle()` defined but never called | MED | Likely TP — orphan function |
| `adapters/firebase/token_verifier.py:10` | `import firebase_admin.auth` unused | LOW | Likely TP — unused import |
| `adapters/docker/runtime.py:13` | `import docker.errors` unused | LOW | Likely TP — unused import |
| `adapters/docker/event_stream.py:12` | `import docker.errors` unused | LOW | Likely TP — unused import |

These are quality findings unrelated to security. None are from the original 9 FPs.

---

## Score

| Metric | Before (original scan) | After (context-aware-rebuild) |
|---|---|---|
| Total security findings | 9 | 3 |
| SQL injection FPs | 6 | 0 |
| FPs remaining | 9 | 3 (admin scope, redis.eval stale-api, token-in-log-msg) |
| Warden status | FAIL (9 security issues) | PASS (0 critical) |
| FP reduction | — | 67% (6/9 eliminated) |

**F1 note:** The codebase has no intentional TP security issues to measure recall against. With 3 remaining FPs and 0 TPs, precision is 0. However, the meaningful metric here is noise reduction: 6 of 9 FPs are gone, each confirmed suppressed by the correct mechanism (noqa linter_suppressions or library catalog), not by coincidence.

---

## LLM Availability Caveat

All LLM providers (Qwen, Claude Code CLI) were unavailable during the scan. This affects:
1. `pattern_confidence = 0.72` finding for admin_auth.py would normally go to LLM for verification — LLM would likely drop it. Under normal operation, the residual FP count may be **2** (redis.eval stale-api + deploy_service token log), not 3.
2. LLM-based `stale-api` and `sensitive-logging` findings (S2, S3) are independent LLM checks. With LLM available, these fire through a different code path; without LLM, they were pre-populated from prior scan cache or run differently. These findings should be re-evaluated under full LLM availability.

---

WARDEN_FREEMCP_RESCAN_DONE
