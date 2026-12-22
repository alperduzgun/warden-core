# WARDEN CONTEXT-AWARENESS — FINAL CONSENSUS DRAFT
**Date:** 2026-05-01 | **Synthesized from:** R1-Claude, R1-Kimi, R2-Claude, R2-Kimi
**Status:** Canonical roadmap — no open disputes

---

## 1. Answer to Meta-Question

With genuine context awareness, `# noqa: S608` *would* be honored automatically — lint annotations are file-level context signals and belong in a unified `linter_suppressions` map read before any check fires. However, this answer reveals only the surface: a truly context-aware warden would not have fired on the asyncpg pattern in the first place, making the annotation unnecessary. The `# noqa` is scar tissue — downstream evidence that the tool already failed and a developer was forced to work around it. The noqa alias (Step 2) silences existing scar tissue; Steps 3–6 remove the conditions that create new scar tissue. Beyond the freemcp 9, genuine context awareness eliminates five FP classes: (1) comparison-literal flags (`scope != "admin"`) via symbol-level binding context; (2) test-fixture credentials via file-role context; (3) ORM method SQL flags via library-semantics catalog; (4) log-message-keyword flags via AST argument vs message-string separation; (5) numeric-cast sanitizer gaps (`int(user_id)`) via symbol-level type flow.

---

## 2. Seven Context Dimensions (locked taxonomy)

| # | Dimension | What it provides |
|---|---|---|
| 1 | **File-level** | Comment annotations (`# noqa`, `# nosec`, `# warden-ignore`), docstrings, import block, file path role (src / test / config / example) |
| 2 | **Symbol-level** | Variable type, value provenance (literal / env-var / user-input / computed), binding context (assignment vs comparison vs function argument) |
| 3 | **Call-graph** | Which Call node consumes the flagged value; argument position (arg 0 = SQL template vs arg 1 = params); caller identity |
| 4 | **Library semantics** | Method-level safety contracts: `asyncpg.execute(sql, *params)` → SQL safe; `redis.eval(script)` → Lua, not Python `eval`; SQLAlchemy `text()` with `:named` → safe |
| 5 | **Framework conventions** | FastAPI `Depends()` injects trusted values; Django ORM `.filter(**kwargs)` generates parameterized SQL; Flask `request.args` is always user-tainted |
| 6 | **Project config** | `pyproject.toml` / `requirements.txt` (which libraries are installed); `.ruff.toml` / `.bandit` (agreed tool suppressions and thresholds) |
| 7 | **Lint history / baselines** | Prior `# noqa`, `# nosec` annotations as secondary suppression signals; existing SARIF baselines; diff-mode (only changed lines) |

---

## 3. Warden's Blindness Per Dimension

| Dimension | What warden sees today | What is invisible |
|---|---|---|
| File-level | ±7 lines around match; `# warden-ignore` only | `# noqa` / `# nosec`; whether matched line is inside `if`/assignment/comparison; file role |
| Symbol-level | Variable name heuristics (`_SORT_CLAUSES`) | Variable type; value flow; whether LHS is compared vs assigned |
| Call-graph | Nothing — regex checks are single-line | The Call node wrapping the flagged string; argument index |
| Library semantics | `_LIBRARY_SAFE_PATTERNS` (regex in context, soft-exclude only) | Structured method signatures; that asyncpg `*params` makes `sql` safe regardless of content |
| Framework conventions | `CodeFile.framework` field populated, never read by checks | Django ORM, FastAPI Depends(), Flask request model |
| Project config | `build_context/parsers/` parses deps but never wires to check logic | Which DB library is installed; existing `.bandit` / `.ruff.toml` agreed suppressions |
| Lint history | None — `SuppressionMatcher` has no noqa handler | All prior human triage annotations; SARIF baselines |

**Root cause in one sentence:** `PipelineContext` carries everything (taint paths, framework, project deps, cross-file context) and IS passed to `SecurityFrame.execute_async` — but every check that produced the freemcp FPs accepts `context=None` and ignores it. Context plumbing stops dead at the check boundary.

---

## 4. Final 7-Step Program

| Step | Title | Files touched | Effort | Prerequisites | FP sub-classes killed |
|---|---|---|---|---|---|
| **1** | Unified CheckContext object | `validation/domain/check.py`, `frames/security/frame.py` | **M** | None | Enables all below |
| **2** | Lint-annotation passthrough (`# noqa` / `# nosec`) | `suppression/matcher.py`, `frames/security/frame.py` | **S** | Step 1 | All 6 asyncpg (already annotated); any future noqa-annotated line |
| **3** | Library-semantics catalog | `frames/security/library_catalog.py` (new), `fp_exclusions.py`, `taint_analyzer.py` | **M** | Step 1 | asyncpg-SQL, eval-namespace (redis.eval), ORM (Django/SQLAlchemy) |
| **4** | Test-file scope filter | `frames/security/frame.py`, `hardcoded_password_check.py`, `secrets_check.py` | **S** | Step 1 | test-creds (conftest fixtures, pytest parametrize data) |
| **5** | Confidence + provenance on every finding | `validation/domain/check.py`, all `*_check.py` implementations | **M** | Steps 1–2 | 0 directly; exposes which dimensions were skipped; enables trust + debug |
| **6** | Cross-pass join: taint suppresses regex findings | `frames/security/frame.py` (post-check aggregation) | **M** | Steps 1, 3 | asyncpg-SQL residue, int-cast sanitizer gap (P3), ORM debug-log (P6) |
| **7** | AST migration of 4 regex checks | `*_check.py` → `*_check_ast.py` behind feature flag | **L** | Step 1 | admin-literal (comparison context), log-message-keyword (P5), symbol-level FP class root |

---

## 5. Decisions Locked

**`# noqa` alias — Step 2 (S, Week 1):**
Ship early as explicit scar-tissue silencer. It is NOT the real fix — Steps 3 and 7 remove the FP conditions that made the annotation necessary. But it respects prior developer triage immediately and costs ~20 lines. Both R2s agreed; only the step number differed. Lock: Step 2.

**AST migration — Step 7 (L):**
Both R2s called it L. Kimi put it at Step 2 (early); Claude put it at Step 4. Final position: Step 7 (last). Justification: it is the highest-effort change, has no unblocked downstream dependents after Steps 1–6 land, and deploying it behind a feature flag means it can ship incrementally without gating shorter wins. Putting it last maximizes the FP reduction delivered before the heavy rewrite ships.

**Library catalog — Step 3 (M):**
Consensus across both R2s. Ships after Step 1 (needs CheckContext.library_catalog field), before Step 6 (cross-pass join needs correct library-safe-sink labels). No dispute.

**Cross-pass taint join — Step 6 (M):**
Claude rated M; Kimi rated L. Lock: **M**. The join is a post-check pass in `frame.py`: iterate regex findings, look up taint results for the same file+function, suppress if no tainted source→sink path exists. The algorithm is straightforward; the complexity is in correctly integrating the library catalog (Step 3 prerequisite). Two to three days is realistic.

**Provenance / confidence — Step 5 (M):**
Claude rated M; Kimi rated S. Lock: **M**. Adding `context_dimensions_checked` to `CheckFinding` and populating it in every check implementation is more than S — it requires touching all check files. Kimi underestimated the breadth.

**Test-file scope — Step 4 (S):**
Both R2s agreed it is S. Step 4 position is natural — immediately after Step 1 provides `is_test_file`, before deeper work in Steps 5–7. No dispute.

**Execution model — Claude's DAG over Kimi's flat sequence:**
Steps 2, 3, and 4 each depend only on Step 1's `CheckContext` object and share no data or code paths with each other. Parallel execution is safe and accelerates delivery by one to two weeks. Kimi's flat sequence 1→2→3→4 implies false dependencies. **Lock: Claude's branching DAG.**

```
Step 1 (M) ─┬─▶ Step 2 (S)  ──┐
             ├─▶ Step 3 (M)  ──┼─▶ Step 5 (M) ──┐
             └─▶ Step 4 (S)  ──┘                 ├─▶ Step 6 (M) ──▶ Step 7 (L)
                                Step 3 (M) ───────┘
```

---

## 6. Week-by-Week Ship Plan

| Week | Steps | Deliverable | FPs killed by end of week |
|---|---|---|---|
| **Week 1** | Step 1 + Step 2 + Step 4 | `CheckContext` wired; `# noqa` honored; test-file exclusion live | ≥6 (asyncpg annotated lines) + test-creds |
| **Week 2** | Step 3 | Library-semantics catalog shipped; `fp_exclusions.py` upgraded to hard-exclude asyncpg, redis.eval | asyncpg-SQL root cause, eval-namespace, ORM |
| **Week 3** | Step 5 + Step 6 | Provenance on findings; cross-pass taint join in frame.py | int-cast residue, debug-log FPs; full asyncpg elimination |
| **Week 4** | Step 7 | AST checks behind feature flag; regressions validated on corpus | admin-literal, log-message-keyword, symbol-level class |

---

## 7. Non-Dispute Items (agreed by both R2 reports)

- **Seven context dimensions:** Same names, same definitions, same order in both R2s. No changes.
- **Root cause of `# noqa` invisibility:** `SuppressionMatcher._inline_patterns` is a closed set; noqa patterns absent. Both R2s confirmed from code read.
- **Two-universe problem:** Taint analyzer (AST-based, accurate) and regex checks (line-based, naive) run independently. Taint results never suppress regex findings. Both R2s identified this from `PipelineContext.taint_paths` vs check `context=None`.
- **Step 1 is the prerequisite for everything:** Both R2s placed unified context object first with no predecessor.
- **Library catalog kills asyncpg class:** Both R2s agreed a structured method-signature catalog (not regex patterns) is the correct fix for asyncpg, redis.eval, and Django ORM FPs.
- **Test-file scope is S effort and independent:** Both R2s agreed. Path heuristic (`/tests/`, `_test.py`, `conftest.py`) is sufficient; no deep inference needed.
- **AST migration is the correct long-term fix for comparison-literal and logging FPs:** Both R2s agreed. Both rated it L. Both said it correctly kills the admin-scope and log-message-keyword FP classes that no regex fix can permanently close.

---

WARDEN_CONTEXT_AWARE_FINAL_DRAFT_DONE
