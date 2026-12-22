# WARDEN CONTEXT-AWARENESS ARCH ANALYSIS — R2 (Kimi) — 2026-05-01

**Core Question:** If warden were genuinely context-aware, would `# noqa: S608` have been honored automatically (without hard-coding the alias)?  
**Answer: Yes.** A context-aware system treats suppression annotations as part of the *file-level context dimension*. A `ContextBuilder` would parse `# noqa`, `# nosec`, and `# warden-ignore` into a unified `linter_suppressions` map (line → rule codes). The check engine queries this map, and a configurable alias-table maps external codes (`S608`) to warden check IDs (`sql-injection`). No per-rule code change is required.

---

## 1. What "Context" Means in Static Analysis

Seven dimensions:

1. **File-level** — comments, annotations (`# noqa`, `# nosec`, `# warden-ignore`), docstrings, file path (test vs src vs config), encoding.
2. **Symbol-level** — variable type, whether a string is an assignment, comparison, or function argument; the source value of a variable; AST node type.
3. **Call-graph** — the Call node that consumes a value; caller identity; parameter position (arg0 vs arg1); whether the sink is inside a loop or branch.
4. **Library semantics** — method signatures (`asyncpg.fetch(query, *params)` is safe; `sqlite3.execute(sql)` is unsafe); module namespaces (`redis.eval` ≠ `builtins.eval`).
5. **Framework conventions** — FastAPI `Depends()` injection, Django ORM QuerySet methods, Pydantic validation, Flask `g` object.
6. **Project config** — `pyproject.toml`, `.ruff.toml`, `.bandit`, `.nosec`, existing SARIF/baseline files.
7. **Lint history / baselines** — previous scan results, learned FP patterns, diff-mode awareness (only changed lines).

## 2. Warden's Current Context Model

| Dimension | What Warden Sees | What Is Invisible |
|---|---|---|
| File-level | Raw text; `# warden-ignore`; `StaticPreFilter` path heuristics | `# noqa`, `# nosec`, docstring intent, file role (test/config/example) |
| Symbol-level | Nothing (regex line scan) | Variable type, assignment vs comparison, source value, AST node type |
| Call-graph | ±7 lines of surrounding text | The Call node consuming the string; caller identity; parameter position |
| Library semantics | `_LIBRARY_SAFE_PATTERNS` (regex, soft-exclude only) | Structured method signatures (asyncpg.fetch(sql, *params) = safe) |
| Framework conventions | `HeuristicClassifier` knows FastAPI/Django exist | How Depends(), QuerySet, ORM sessions work |
| Project config | `pyproject.toml` parsed for dependencies only | `.ruff.toml`, `.bandit`, `.nosec`, existing suppression baselines |
| Lint history | `learned_patterns.yaml` (coarse rule+file+message patterns) | SARIF/bandit baseline integration, diff-mode awareness |

**Specifically for `SQLInjectionCheck`:**
- **Input window:** matched line + ±7 context lines (up to 15 lines total).
- **Why `# noqa` is invisible:** `SuppressionMatcher._inline_patterns` is a closed set of warden-specific regexes. There is no cross-tool suppression abstraction.
- **Why taint AST doesn't feed back:** `TaintAnalysisService` runs in a separate pipeline phase and stores results in `self._results`. `ValidationCheck.execute_async` receives a generic `context: Any | None` — not a `TaintAnalysisService` instance. `SQLInjectionCheck` does not implement the `TaintAware` mixin, so it never queries taint paths.

## 3. Seven Context-Failures Beyond the 9 freemcp FPs

| # | Scenario | Missing Context Dimension | Likely Check That Fires |
|---|---|---|---|
| 1 | FastAPI `Depends(get_db)` → `db.execute(f"SELECT … {x}")` | Framework convention (Depends injection) + Library semantics (SQLAlchemy session with params) | sql-injection |
| 2 | Django `User.objects.filter(email=email)` | Framework ORM semantics (QuerySet.filter is not raw SQL) | taint sink match on `.filter` |
| 3 | `os.environ.get("SECRET", "default")` fallback string | Symbol-level source value (os.environ is safe; default is not a secret) | hardcoded-password |
| 4 | Pydantic `role: str = Field(default="admin")` | File-level/schema context (contract definition, not runtime assignment) | hardcoded-password |
| 5 | `tests/conftest.py` with `cursor.execute("DELETE FROM test_table")` | File-level path context (test fixture, intentional destructive op) | sql-injection |
| 6 | `config/defaults.py` with `DEFAULT_API_KEY = "dev-key"` | Project-config context (dev defaults are documented, not deployed secrets) | hardcoded-password |
| 7 | `yaml.load(stream, Loader=yaml.SafeLoader)` split across lines | Call-graph context (explicit SafeLoader kwarg makes it safe) | py-yaml-unsafe |

## 4. Systematic Program to Raise Context Awareness

| Step | Action | Effort | Prerequisites | FPs Killed |
|---|---|---|---|---|
| 1 | **Unified Context object** — fields: `file_type` (test/src/config/example), `ast_module`, `imports`, `framework`, `project_config` (from pyproject.toml/.ruff.toml), `linter_suppressions` (line_no → rule codes), `taint_paths`, `call_graph`. Built by `ContextBuilder`; consumed by every `execute_async`. | M | None | Enables all following steps |
| 2 | **AST migration for regex checks** — Rewrite `sql_injection_check.py`, `hardcoded_password_check.py`, `sensitive_logging_check.py` to use Python `ast` (or `python_ast_provider.py`) instead of line regex. Inspect node types (Assign vs Compare vs Call). | L | Step 1 | Symbol-level + Call-graph FPs (all SQL, password, logging) |
| 3 | **Library-semantics catalog** — YAML schema mapping library methods to safety: `asyncpg.fetch(query, *args) → parameterized:true`, `redis.asyncio.Redis.eval → safe:true`. Consumed by `FPExclusionRegistry` and taint sink matcher. | M | Step 1 | Library-semantic FPs (asyncpg, redis, Django ORM, SQLAlchemy) |
| 4 | **Suppression alias-table** — Map external linter codes to warden check IDs (`S608 → sql-injection`, `S105 → hardcoded-password`, etc.). Load into `SuppressionMatcher` from `Context.linter_suppressions`. | S | Step 1 | All `# noqa` / `# nosec` annotated lines |
| 5 | **Confidence + provenance gating** — Enforce `detection_source` (regex/ast/taint/llm) and `context_dimensions` on every `CheckFinding`. Drop regex-only findings below 0.85 unless taint or AST corroborates. | S | Steps 1–2 | Low-confidence regex FPs across all checks |
| 6 | **Test-file awareness** — Use `Context.file_type` to hard-exclude test/config/example files from security frames. Expand `StaticPreFilter` to detect `@pytest.fixture`, `def test_*`. | S | Step 1 | Test-file FPs |
| 7 | **Cross-pass joins (taint → regex suppressor)** — In the findings post-processor, for every regex finding, check if taint analysis proved zero tainted source→sink paths for that sink type in the enclosing function. If safe, hard-exclude. | L | Steps 1–3 | Regex-only findings where taint proves const-only strings |

**Sequencing:** Steps 1 → 4 → 6 can ship in Week 1 (all S/M, high leverage). Steps 2 → 3 → 5 → 7 follow in Weeks 2–3.

---

WARDEN_CONTEXT_AWARE_R2_KIMI_DONE
