# WARDEN-CONTEXT-AWARE-R2-CLAUDE — Architectural Framing: Context as the Disease
**Date:** 2026-05-01 | **Analyst:** Claude (R2, independent) | **Builds on:** R1 Claude + R1 Kimi

---

## 1. What "Context" Means in Static Analysis

Static analysis has seven independent context dimensions. Each dimension narrows the space of plausible interpretations of a code fragment:

| Dimension | What it provides |
|---|---|
| **File-level** | Surrounding scope, comment annotations (`# noqa`, `# warden-ignore`), docstrings, import block, file role (model/router/test) |
| **Symbol-level** | Variable type, value provenance (literal / env-var / user-input / computed), binding context (assignment vs comparison vs function argument) |
| **Call-graph** | Who calls the function containing the flagged line; which argument receives the SQL string (execute first arg = safe template vs second arg = safe params) |
| **Library semantics** | asyncpg `.execute(sql, *params)` is safe; sqlite3 `.execute(sql)` is not; redis `.eval(script)` is Lua, not Python; SQLAlchemy `text()` with `:named` is safe |
| **Framework conventions** | FastAPI `Depends()` enforces injected values; Django ORM `.filter(**kwargs)` never constructs raw SQL; Flask `request.args` is always user-tainted |
| **Project config** | `requirements.txt` / `pyproject.toml` reveals which libraries are installed; `.ruff.toml` / `.bandit` / `pyrightconfig.json` reveal prior analysis decisions and agreed suppressions |
| **Lint history** | Existing `# noqa`, `# nosec`, `# type: ignore` annotations represent prior human triage — they are a secondary suppression signal, not noise |

Each missing dimension multiplies the FP rate. A check that sees only the matched line (dimension 0 — raw text) will fire on everything that looks syntactically suspicious, regardless of semantics.

---

## 2. Warden's Current Context Model: An Audit

`PipelineContext` is the richest object in the codebase. It carries: `project_context`, `framework`, `taint_paths`, `cross_file_context`, `dependency_graph_forward`, `project_root`. It is passed all the way to `SecurityFrame.execute_async(code_file, context)`. The frame uses it for cross-file taint lookup (line 357 in `frame.py`) and LLM prompt enrichment (lines 397–412).

**The gap:** frame.py calls `check.execute_async(code_file, check_context or context)` — but every check that produced the freemcp FPs accepts `context=None` and then ignores the parameter entirely. The context plumbing exists at the frame level and stops dead at the check boundary.

| Dimension | Warden sees | Warden misses |
|---|---|---|
| File-level | ±7 lines around match | `# noqa`/`# nosec` annotations; whether matched line is in an `if`/assignment/comparison |
| Symbol-level | Variable name (heuristic patterns for "safe" names like `_SORT_CLAUSES`) | Variable type, value flow, whether LHS is being compared vs assigned |
| Call-graph | Nothing — regex checks are single-line | Caller of the SQL f-string; which argument index receives it |
| Library semantics | Partial — `_LIBRARY_SAFE_PATTERNS` covers known redis/asyncpg PATTERNS in context, not call semantics | That asyncpg `.execute(sql, *params)` makes `sql` safe regardless of content |
| Framework conventions | `CodeFile.framework` field populated but never read by any check | Django ORM safe, FastAPI Depends() injects trusted values |
| Project config | `build_context/parsers/` exists; never wired to check logic | Which DB library is installed determines which SQL sink model applies |
| Lint history | None — `# noqa: S608` is invisible to `SuppressionMatcher` | Existing human triage annotations |

**The `# noqa` question answered directly:**
With genuine context awareness, `# noqa: S608` would NOT be honored automatically — it is an instruction, not a semantic signal. A context-aware analyzer that understood `asyncpg.execute(sql, *params)` would never have fired in the first place; the developer would never have needed to write `# noqa`. `# noqa` is downstream evidence that the tool has already failed — it marks the scar tissue where a check fired incorrectly and a human was forced to annotate around it. The right fix is not to read the scar tissue; it is to not create the wound.

**The two-universe problem:**
The taint analyzer (`taint_python.py`) uses a full Python AST and would correctly see that the `where` variable in `f"SELECT * FROM servers {where}"` is built from `$1, $2` placeholders, not from `request.query_params`. But taint results live in `PipelineContext.taint_paths` — a dict keyed by file path. The SQL injection check at the bottom of the stack never queries this dict. Two analysis universes that do not talk.

---

## 3. Seven Predicted FP Classes Beyond the FreeMCP 9

These are novel FP scenarios warden would produce today, derived from the missing context dimensions above.

**P1 — FastAPI `Depends()` scope comparison** (missing: symbol-level binding context)
```python
async def admin_route(scope: str = Depends(verify_jwt_scope)):
    if scope not in ("admin", "superuser"):
        raise HTTPException(403)
```
`hardcoded_password_check`: `"admin"` and `"superuser"` in COMMON_PASSWORDS, no assignment context filter.

**P2 — Django ORM kwargs filter** (missing: library semantics / call-graph)
```python
users = User.objects.filter(**validated_filters)
```
If `validated_filters` originates from `request.GET`, taint would trace it into `.filter()`. Warden taint TAINT_SINKS does not include Django ORM methods (which generate parameterized SQL internally). Predicted: false taint path SQL injection.

**P3 — Numeric type cast not recognized as SQL sanitizer** (missing: symbol-level type)
```python
page = int(request.query_params["page"])
query = f"SELECT * FROM items LIMIT {page} OFFSET {page * size}"
```
`int()` makes injection impossible. KNOWN_SANITIZERS for `SQL-value` contains `parameterized_query`, `sqlalchemy.text`, `prepared_statement` — not `int`, `float`, `Decimal`, `uuid.UUID`. Taint flows through; regex check fires.

**P4 — Test credential fixtures** (missing: file-role / test scope)
```python
# tests/conftest.py
@pytest.fixture
def admin_user():
    return {"username": "admin", "password": "TestPass123!"}
```
`hardcoded_password_check` fires on `"TestPass123!"`. There is no test-file scope suppression. The file path contains `/tests/` but no check reads it.

**P5 — Structured log `extra={}` key names** (missing: symbol-level — key vs value)
```python
logger.info("Request completed", extra={"token_type": "bearer", "user_id": uid})
```
`sensitive_logging_check` matches `token` in `code_part`. The VALUE being logged is the string `"bearer"` — not any token. But the check scans the entire line for `_SENSITIVE_NAMES`, conflating dict key names with logged values.

**P6 — SQLAlchemy `text()` inside f-string for debug logging** (missing: call-graph intent)
```python
stmt = text("SELECT * FROM users WHERE id = :id")
logger.debug(f"Executing: {stmt}")  # logs the compiled statement object, not user data
```
SQL injection check fires on `f"...{stmt}"` because it contains no SQL keyword directly; but if the ORM statement repr includes `SELECT` in its string form, it would. Simultaneously, `_FSTRING_SENSITIVE` in sensitive_logging might fire if the stmt repr contains "id".

**P7 — `eval` in a compile-time metaclass or DSL** (missing: call-graph / library semantics)
```python
class Schema(BaseModel):
    validators: dict = {"age": eval("lambda x: x > 0")}  # pydantic validator DSL
```
OR more practically, `jinja2.Environment().from_string(template).render(...)` — Jinja's internal calls involve `compile` and method names that match `CODE-execution` sinks. Taint from any user-influenced template variable would trigger. Missing: Jinja2 is a known-safe templating library (it auto-escapes).

---

## 4. Systematic Program to Raise Context Awareness

### Step 1 — Unified CheckContext object (S, prerequisite for all others)
**What:** Define a `CheckContext` dataclass passed into every check's `execute_async`. Fields: `taint_paths_for_file: list[TaintPath]`, `library_catalog: LibraryCatalog`, `is_test_file: bool`, `project_deps: frozenset[str]`, `suppression_hints: list[str]` (raw annotation strings from the file).
**Where:** `src/warden/validation/domain/check.py` + `frame.py` (populate and pass).
**Kills:** Nothing directly, but enables Steps 2–7.

### Step 2 — Lint-annotation passthrough (`# noqa` / `# nosec` / `# type: ignore`) (S, 1–2h)
**What:** Read all inline lint annotations from `code_file.content` once (at frame entry, not per-check), store as `suppression_hints` in `CheckContext`. `SuppressionMatcher` checks them as a new Layer 0.5. Map `S608→sql-injection`, `B608→sql-injection`, `S105→hardcoded-password`, etc. via a 20-line alias table.
**Where:** `src/warden/suppression/matcher.py` + `frame.py`.
**FPs killed:** Any project already using ruff/bandit (all 6 asyncpg + any future annotated lines).

### Step 3 — Library-semantics catalog (M, 1–2 days)
**What:** A YAML/Python module: `src/warden/validation/frames/security/library_catalog.py`. Three categories:
- `safe_sinks`: `asyncpg.(execute|fetch|fetchrow|fetchval)` with `*params` → SQL safe
- `aliased_builtins`: `redis.*.eval` → NOT Python `eval`; `jinja2.Environment.from_string` → templated, not raw SQL
- `orm_safe`: `django.db.models.QuerySet.(filter|exclude|get|annotate)` → always parameterized

**Where:** Consumed in Step 1's `CheckContext.library_catalog`, populated from `project_deps` (from `build_context/parsers/`).
**FPs killed:** P2 (Django ORM), P7 (jinja2/redis eval), FP #4 (redis.eval), all asyncpg SQL FPs.

### Step 4 — AST migration of 4 regex checks (L, 1 week)
**What:** Replace the line-level regex in `sql_injection_check`, `hardcoded_password_check`, `sensitive_logging_check`, and eval-detection (taint) with Python `ast`-based visitors. Key gains:
- `hardcoded_password`: distinguish `ast.Compare` (scope != "admin") from `ast.Assign` (password = "admin")
- `sensitive_logging`: extract actual argument nodes, not the whole line; only flag when the AST argument's name matches `_SENSITIVE_NAMES`, not the message string
- `sql_injection`: identify the call-site expression wrapping the f-string (is it `execute(sql, *params)` or `execute(sql)`?)

**Where:** `src/warden/validation/frames/security/_internal/` — new `*_check_ast.py` behind a feature flag.
**FPs killed:** P1 (comparison context), P5 (log key vs value), FP #3 (admin scope), FP #5 (token in message). This is the highest-leverage structural change.

### Step 5 — Cross-pass join: taint results suppress regex findings (M, 2–3 days)
**What:** After all checks run, join taint results back to regex check findings. If taint analysis found NO path from a user-input source to the line flagged by a regex check, lower that finding's `pattern_confidence` to 0.20 (hard-suppress threshold). This closes the two-universe problem.
**Where:** `src/warden/validation/frames/security/frame.py` — post-check aggregation step.
**Prerequisite:** Step 1 (CheckContext carries taint paths). Step 3 (library catalog labels asyncpg as safe-sink).
**FPs killed:** FP #1–6 (asyncpg SQL), P3 (int() cast), P6 (debug logging of ORM object).

### Step 6 — Test-file scope filter (S, 2–3h)
**What:** Populate `CheckContext.is_test_file` based on `code_file.path` heuristic: path contains `/tests/`, `/_test`, `/conftest.py`, filename ends `_test.py` or `test_*.py`. Checks read this flag and lower `pattern_confidence` to 0.25 for credential-class findings (hardcoded-password, secrets). LLM verification then drops them.
**Where:** `frame.py` (populate) + `hardcoded_password_check.py` + `secrets_check.py` (read).
**FPs killed:** P4 (test fixtures), any test-scoped credential literal.

### Step 7 — Confidence + provenance on every finding (M, 1–2 days)
**What:** Every `CheckFinding` carries a `context_dimensions_checked: list[str]` field listing which dimensions were evaluated (e.g. `["file-level-7lines", "noqa-absent", "taint-not-run"]`). Surfaced in the report. Enables users to understand WHY a finding fired and which context was missing — and lets the team track which dimensions improve as the program above is executed.
**Where:** `src/warden/validation/domain/check.py` (add field) + all check implementations.
**FPs killed:** 0 directly, but eliminates the "why did this fire?" conversation and builds trust with users.

### Execution order and dependencies

```
Step 1 (CheckContext) ─┬─▶ Step 2 (noqa passthrough)   [quick win, S, kills ≥6 FPs]
                       ├─▶ Step 3 (library catalog)     [enables Steps 5, kills library FPs]
                       ├─▶ Step 6 (test-file scope)     [quick win, S, kills P4]
                       └─▶ Step 7 (provenance)          [trust-building, M]
Step 3 ────────────────▶ Step 5 (cross-pass join)       [M, kills asyncpg residue]
Step 1 ────────────────▶ Step 4 (AST migration)         [L, kills comparison/logging FPs]
```

Step 2 and Step 6 are the minimal tonight wins. Step 4 is the correct long-term fix. Steps 3 and 5 together eliminate the category of library-semantics FPs permanently without requiring per-project annotation.

---

WARDEN_CONTEXT_AWARE_R2_CLAUDE_DONE
