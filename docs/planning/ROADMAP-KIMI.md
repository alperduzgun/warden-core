# Warden-Core Implementation Roadmap

**Date:** 2026-06-11 · **Sources:** `WCORE-SOLUTIONS.md` (gaps G1-G9, SQLite GraphStore, VerifierPanel, phased path) + `WCORE-CODEGRAPH-INTENT.md` (intent 3-layer design, codegraph validation, local↔CI portability) · **Scope:** implementation-ready plan for a small team (2-3 engineers)

---

## 1. The Hard Calls (Upfront Positions)

These are the reconciled decisions that will be defended in roadmap clash. They drive every phase below.

### 1.1 SQLite GraphStore — default now, Kuzu never (unless a fork wins)

**Position:** Tree-sitter + SQLite (`sqlite3`, stdlib) is the sole default `GraphStore` backend. A Kuzu-fork extra (`pip install warden-core[graph-kuzu]`) is scaffolding-only until a fork earns governance stability.

**Justification:**
- **codegraph** (46.7k★, MIT, June 2026) independently validated this exact stack: tree-sitter + SQLite + WAL + FTS5. It measured ~16% cheaper / ~58% fewer tool calls vs. file-grep agents.
- Both "real graph DB" candidates in this space were **archived within 12 months**: KuzuDB (Oct 2025) and GitHub stack-graphs (Sept 2025). Embedding an abandoned C++ dependency into a tool that promises offline-first stability is reckless.
- warden-core's queries are shallow (1-5 hops, capped at depth 10). SQLite recursive CTEs are fast at this depth. No current query needs Cypher.
- Zero new dependencies preserves the existing install footprint and Rust/Python build story.

### 1.2 Intent Layer — deterministic Layer A is MVP; LLM Layer B is opt-in enrichment

**Position:** Layer A (path patterns + AST shape + naming conventions + graph centrality, zero LLM tokens) ships in MVP and runs during every `graph build`. Layer B (one small LLM call per symbol, cached by body-hash) is a configurable, budgeted enrichment that defaults ON locally and OFF in CI. Layer C (git-parse change intent) is deterministic and always on.

**Justification:**
- Layer A alone answers "is this a test seeder or a route handler" — the README §13 promise — with 100% determinism. It costs nothing and never flakes.
- Layer B's full-repo initial pass is ~1M fast-tier tokens (~3k eligible symbols × 350 tokens). That's free on Ollama overnight or skippable entirely. Making it mandatory would slow installs and violate the "works on a plane" identity.
- The CI policy (`pr_ci: cached_only`) guarantees PR checks never spend LLM tokens on intent. Main/nightly builds MAY spend fast-tier tokens to refresh summaries, which PRs then inherit via cache.

### 1.3 VerifierPanel — replaces single-judge inside Verification phase (3.5)

**Position:** The panel is a drop-in replacement for `_verify_one` in `FindingVerificationService`. Upstream filters (heuristic alpha, cache, high-precision exemptions) stay untouched. The panel only sees findings that would have reached the single judge today.

**Justification:**
- This is the minimal-intrusion insertion point: same phase, same context objects, same output shape (`Finding` list).
- Moving it earlier (into Classification) violates phase boundaries — Classification selects frames, it doesn't judge findings. Moving it later (post-Fortification) wastes fortification effort on FPs.
- CI mode today disables Verification entirely (G6). The panel's `ci: fast_only` config runs V1+V2 on fast tier locally, fixing the "no FP filter in CI" hole without requiring smart-tier keys on ephemeral runners.

### 1.4 CI Cache Strategy — `cached_only` PR, `fast_only` main

**Position:**
- **PR checks:** `pr_ci: cached_only` — zero LLM calls. Layer A intent only. VerifierPanel runs V1+V2 fast tier if local LLM is available, otherwise degrades to prompt-diversity single-judge.
- **Main / nightly:** `main_ci: fast_only` — fast-tier LLM calls allowed for Layer B intent refresh and panel V3. The built graph + intent cache is saved under the merge SHA.

**Justification:**
- PR checks must be deterministic, fast, and fork-safe. A fork PR cannot expose secrets; `cached_only` guarantees no API-key dependency.
- Main builds run in a trusted context with secrets. The cost of one fast-tier pass is amortized across every subsequent PR that hits the cache.
- This mirrors the existing baseline-autopilot pattern (`generate-baseline.yml` runs on `push: main`, PRs consume the baseline).

---

## 2. MVP Cut Line

**MVP = Phases 0 → 1 → 2 → 3.**

This is the smallest sequence that delivers the four core promises end-to-end:

| Promise | MVP Phase that delivers it |
|--------|---------------------------|
| **Scan once, query forever** | P1 (SQLite GraphStore) + P2 (incremental sync) |
| **Token-efficient** | P1 (DB-backed `who_uses`/`callers` replace O(E) Python scans) |
| **FP-resistant** | P3 (VerifierPanel with `ci: fast_only` — FP filter finally runs in CI) |
| **Project-wide graph survives scoped scans** | P0 (G1 merge guard) + P1 (DB decoupled from scan scope) |

**Post-MVP (P4-P6):** language expansion, intent enrichment, framework routes, and advanced MCP tools. These are high-value but not required for the core architectural promise to be real.

---

## 3. Phases — Build Order, Deliverables, Effort, Risk

### P0 — Stop the Bleeding
**Goal:** Fix the critical wiring bug that destroys project-wide intelligence on every scoped scan, and unblock distribution.

| | Detail |
|---|---|
| **Gaps closed** | G1 (graph clobber), G7 (version drift, Action marketplace) |
| **Effort** | 3–5 days (1 engineer) |
| **Risk** | Low |
| **Standalone value?** | **Yes** — stops silent data loss immediately; makes the GitHub Action installable |

**Deliverables (files / modules / commands):**

1. `src/warden/analysis/application/pre_analysis_phase.py` — add scope-check before `saver.save_code_graph()`:
   - If `scan_scope != project_root` (detected via `code_files` list vs. `Path.cwd().rglob("*")` membership), skip unconditional overwrite and emit a warning.
2. `src/warden/analysis/application/intelligence_saver.py` — implement `merge_code_graph()`:
   - Load existing JSON graph, merge new nodes/edges for files in scope, delete nodes for files removed from scope, write back. Short-lived until P1 replaces JSON entirely.
3. `pyproject.toml` — version reconciled to `3.0.0` with `CHANGELOG.md` updated.
4. `action.yml` — publish to GitHub Marketplace (issue #506; requires repo admin, not code).
5. `docs/CHANGELOG.md` — add `[3.0.0]` header or reconcile with existing `2.6.0` entry.

**Ordering rationale:** Must be first. Every scoped scan run by a developer or CI job today corrupts the intelligence layer. No downstream phase is credible while G1 is live.

---

### P1 — GraphStore Foundation (SQLite Backend)
**Goal:** Replace the JSON blob with a durable, queryable, project-wide SQLite database that scoped scans cannot clobber.

| | Detail |
|---|---|
| **Gaps closed** | G1 (permanently, via DB architecture), G3 (incremental-ready schema), G4 (indexes replace O(E) scans) |
| **Effort** | 1.5–2 weeks (1 engineer, the critical-path phase) |
| **Risk** | **Medium** — interface design must survive 6 phases of additions without migration hell |
| **Standalone value?** | **Yes** — queries are instant and reliable even before incremental sync is wired |

**Deliverables:**

1. **Interface + Backend**
   - `src/warden/analysis/infrastructure/graph_store.py` — `GraphStore` abstract base class (ABC) with methods:
     - `build(files: list[Path])`, `sync(changed: list[Path], deleted: list[Path])`
     - `who_uses(fqn: str) -> list[SymbolRow]`, `callers(fqn: str)`, `callees(fqn: str)`
     - `impact(target: str, max_depth: int) -> list[ImpactRow]`, `search(pattern: str) -> list[SymbolRow]`
     - `close()`, `status() -> GraphStatus`
   - `src/warden/analysis/infrastructure/sqlite_graph_store.py` — SQLite implementation (WAL mode, single `.warden/intelligence/graph.db`).

2. **Schema** (embedded as SQL file + runtime migration):
   - `src/warden/analysis/infrastructure/schema/v1.sql` — tables: `files`, `symbols`, `edges`, `graph_meta`; indexes on `symbols(name, file_id)`, `edges(source_id, relation)`, `edges(target_id, relation)`.

3. **Query Library**
   - `src/warden/analysis/infrastructure/queries.py` — canned SQL for `who_uses`, `impact` (recursive CTE), `dependency_chain`. Replaces the Python BFS in `analysis/domain/code_graph.py:134-156`.

4. **CLI Commands**
   - `src/warden/cli/commands/graph_build.py` — `warden graph build [--force]` (full project parse, all languages present in `src/warden/ast/`).
   - `src/warden/cli/commands/graph_status.py` — `warden graph status` (file count, symbol count, edge count, last build head, intent coverage %).

5. **MCP Adapter Update**
   - `src/warden/mcp/tools/audit_adapter.py` — replace JSON-file load with `GraphStore` queries. Remove the 60s timeout on JSON deserialization.

6. **Domain Model Preservation**
   - `src/warden/analysis/domain/code_graph.py` — keep `CodeGraph`, `SymbolNode`, `Edge` as pure Pydantic models used by extractors and for JSON snapshot export. Remove persistence logic.

7. **Tests**
   - `tests/analysis/infrastructure/test_sqlite_graph_store.py` — CRUD, query correctness, WAL concurrency, 10k-symbol load test.

**Key design decision:** The `GraphStore` ABC is the contract that insulates the rest of the codebase from the Kuzu-fork experiment later. All future phases (intent, routes, multi-language) add tables/columns; they do not change the interface.

---

### P2 — Incremental Sync + CI Portability
**Goal:** Make the graph update in seconds for a typical PR diff, and make CI behave identically to local.

| | Detail |
|---|---|
| **Gaps closed** | G3 (incremental maintenance), G1 (CI scoped scans now safe via sync), enables CI parity |
| **Effort** | 1 week (1 engineer; can start once P1 schema is stable) |
| **Risk** | Low |
| **Standalone value?** | **Yes** — CI runs go from "full rebuild" to "5-second sync" |

**Deliverables:**

1. **Sync Service**
   - `src/warden/analysis/services/graph_sync_service.py` — algorithm:
     - Read `graph_meta.git_head`.
     - `git diff --name-only <stored_head>...HEAD` + `git status --porcelain` for untracked/modified.
     - For deleted files: `DELETE FROM files WHERE path = ?` (CASCADE removes symbols+edges).
     - For changed files: hash comparison using Rust discovery sha2; if mismatch, parse single file, `BEGIN; DELETE symbols/edges WHERE src_file_id = ?; re-INSERT; COMMIT`.
     - Re-resolution pass: `UPDATE edges SET target_id = ... WHERE target_id IS NULL AND target_fqn_hint IN (changed-file symbols)`.
     - `UPDATE graph_meta SET value = <HEAD> WHERE key = 'git_head'`.
   - `src/warden/analysis/services/hash_reconciliation.py` — connect-time check for MCP server startup (codegraph-inspired staleness insurance).

2. **CLI Command**
   - `src/warden/cli/commands/graph_sync.py` — `warden graph sync [--base <sha>]`.

3. **Hook Integration**
   - `src/warden/cli/commands/scan.py` — pre-scan hook: if `--diff` or scoped scan, run `graph_sync` automatically before Pre-Analysis, then let Pre-Analysis read from DB (never write project graph).

4. **GitHub Action Integration**
   - `.github/workflows/warden-graph-main.yml` — new workflow (mirrors `generate-baseline.yml`):
     - Triggers: `push: main`, `schedule: cron` (nightly).
     - Steps: checkout with `fetch-depth: 0` → `warden graph build` → `actions/cache` save with key `warden-graph-v1-${{ runner.os }}-${{ github.sha }}`.
   - `action.yml` — add before "Run Warden Scan":
     - `actions/cache@v4` restore step for `.warden/intelligence/graph.db`.
     - Build-or-sync step: `warden graph sync --base "${GITHUB_BASE_REF:-HEAD~50}" || warden graph build`.
     - `warden graph status` logged for visibility.

5. **Config Knobs**
   - `src/warden/config.py` — add `graph.intent.local`, `graph.intent.main_ci`, `graph.intent.pr_ci` enums (`hybrid`, `fast_only`, `cached_only`).

6. **Tests**
   - `tests/analysis/services/test_graph_sync.py` — simulate rename, delete, add, unchanged; assert row counts and `git_head`.

**Ordering rationale:** Depends on P1 (needs DB schema). Can overlap with P1 final review days. Must precede P3 because VerifierPanel's CI story requires the graph to be pre-built and synced, not rebuilt per PR.

---

### P3 — VerifierPanel (Multi-Agent FP Checking)
**Goal:** Replace the single LLM judge with three independent verifiers + agreement rule, and finally enable FP filtering in CI.

| | Detail |
|---|---|
| **Gaps closed** | G6 (CI disables verification → `ci: fast_only` panel), G9 (graph evidence only served 3 finding types), G6 fallback confidence 0.5 hole |
| **Effort** | 2 weeks (1–2 engineers; most complex logic phase) |
| **Risk** | **Medium-High** — agreement heuristics need corpus-gated validation before default-enable |
| **Standalone value?** | **Yes** — FP rate drops immediately; SARIF gains trust signals; CI finally runs the filter |

**Deliverables:**

1. **Panel Core**
   - `src/warden/analysis/services/verifier_panel.py` — `VerifierPanel` class:
     - `evaluate(finding: Finding, context: ScanContext) -> PanelVerdict`
     - Agreement rule (jerico-style): 3/3 TP → CONFIRM; 3/3 FP → SUPPRESS + auto-corpus-log; 2/1 high-conf → majority wins; contested → tiebreaker.
     - Tiebreaker: smart-tier call with all evidence + minority rationales, confidence capped at 0.85.
     - Fail-safe: CRITICAL/HIGH contested findings pass through with `panel_status: contested`; MEDIUM/LOW suppressed.

2. **Angle Verifiers**
   - `src/warden/analysis/services/verifier_angles.py` — three independent callables:
     - `V1_Exploitability` — `context_slicer` slice + taint path evidence. Fast tier.
     - `V2_Reachability` — graph evidence (`who_uses`, test-only flag, entry-point reachability). Fast tier.
     - `V3_Intent` — project purpose + file role + suppression history. Smart tier.
   - Each returns strict JSON: `{verdict: "TP"|"FP"|"UNCERTAIN", confidence: float, rationale: str}`.

3. **GraphQueryService Extension**
   - `src/warden/analysis/services/graph_query_service.py` — add security-finding evidence collection:
     - For `security` frame findings: map sink symbol → callers, taint-source symbols, test-file flag.
     - For `architecture` findings: keep existing orphan/unreachable/missing_mixin.

4. **Pipeline Integration**
   - `src/warden/analysis/services/finding_verifier.py` — replace `_verify_one` with `panel.evaluate()` for panel-eligible findings. Keep legacy single-judge as `panel.enabled: false` fallback.
   - `src/warden/pipeline/pipeline_phase_runner.py` — change CI mode: instead of `enable_issue_validation = False`, set `panel.ci_mode = "fast_only"` (runs V1+V2 only, skips V3 if no fast-tier provider).

5. **Learning Loop Integration**
   - Unanimous FP suppressions auto-append to `.warden/corpus/<project>_panel_fp.py`.
   - Triggers existing `--auto-improve` pipeline if configured.

6. **Corpus A/B Gate**
   - `src/warden/cli/commands/corpus_eval.py` — add `--panel` flag.
   - Acceptance: `panel_f1 >= single_judge_f1` AND `panel_fp_rate < single_judge_fp_rate` on `verify/corpus/`.

7. **SARIF + MCP**
   - SARIF `properties.warden:panelVotes` — e.g., `"3/3 TP"` or `"2/1 FP (contested)"`.
   - MCP tool `warden_verify_finding` — external agents can submit claims for panel review.

8. **Config Schema**
   - `.warden/config.yaml`:
     ```yaml
     verification:
       panel:
         enabled: true
         verifiers: 3
         agreement: majority
         tiebreaker_tier: smart
         max_panel_findings: 50
         ci: fast_only
     ```

9. **Tests**
   - `tests/analysis/services/test_verifier_panel.py` — mock verifiers, test all agreement combinations, test tiebreaker, test fail-safe severity logic.

**Ordering rationale:** Depends on P1 (needs GraphStore for V2 reachability evidence). Benefits from P2 (CI sync makes panel fast in CI) but does not strictly block on it — the panel works locally first. Must precede P6 because SARIF metadata is part of the polished surface.

---

### P4 — Multi-Language Extractors
**Goal:** Fulfill the Tier-1 JS/TS and Tier-2 Go/Java AST promises by wiring existing tree-sitter grammars into the graph.

| | Detail |
|---|---|
| **Gaps closed** | G2 (Python-only graph), G5 (partial — better cross-file name resolution via per-language import tracking) |
| **Effort** | 2–3 weeks (1 engineer; mechanical but tedious) |
| **Risk** | Low — tree-sitter queries are well-documented; existing AST cache already parses these languages |
| **Standalone value?** | **Yes** — JS/TS teams get full audit context, orphan detection, and impact analysis |

**Deliverables:**

1. **Extractor Interface**
   - `src/warden/analysis/services/extractors/base_extractor.py` — `BaseExtractor` ABC with `extract(file_path, ast_tree) -> (list[Symbol], list[Edge])`.

2. **Per-Language Extractors**
   - `src/warden/analysis/services/extractors/python_extractor.py` — refactored from `code_graph_builder.py:98-400`.
   - `src/warden/analysis/services/extractors/javascript_extractor.py` — JS/TS (Tier-1 promise). Tree-sitter queries for `function_declaration`, `class_declaration`, `call_expression`, `import_statement`, `export_statement`.
   - `src/warden/analysis/services/extractors/go_extractor.py` — Go (Tier-2). Package-level resolution.
   - `src/warden/analysis/services/extractors/java_extractor.py` — Java (Tier-2). Class/method + import edges.

3. **Build Pass Integration**
   - `src/warden/cli/commands/graph_build.py` — dispatch to correct extractor by `tree_sitter_language_id`.

4. **LSP Confirmation Write-Back**
   - `src/warden/lsp/audit_service.py` — after chain validation, write `lsp_confirmed = 1` to `edges` table for validated CALLS edges.

5. **Tests**
   - `tests/analysis/services/extractors/test_js_extractor.py` — sample Express/FastAPI files, assert symbol/edge counts.
   - `tests/analysis/services/extractors/test_go_extractor.py`
   - `tests/analysis/services/extractors/test_java_extractor.py`

**Ordering rationale:** Depends on P1 (needs `GraphStore` to write into). Can run **in parallel with P3** after P1 is stable — the panel gets sharper with better graph evidence, but the V1 exploitability angle (taint-based) and V3 intent angle are language-agnostic. Can also parallel with P5 (intent Layer A is language-agnostic over symbols).

---

### P5 — Intent Layer
**Goal:** Add "what is this for" and "why did it change" to every symbol, deterministically first, LLM second.

| | Detail |
|---|---|
| **Gaps closed** | G8 partially (thin memory/brain features), README §13 intent-driven validation promise |
| **Effort** | 1.5–2 weeks (1 engineer; can parallel with P4 after P1) |
| **Risk** | Low-Medium — Layer A is safe; Layer B LLM output needs strict JSON schema + retry logic |
| **Standalone value?** | **Yes** — intent queries work immediately with Layer A; Layer B is additive |

**Deliverables:**

1. **Schema Additions**
   - `src/warden/analysis/infrastructure/schema/v2.sql` — `symbol_intent`, `change_intent`, `graph_fts` (FTS5 virtual table over `fqn`, `name`, `docstring_head`, `intent_summary`, `tags`).

2. **Layer A — Deterministic Classifier**
   - `src/warden/analysis/services/intent_classifier.py` — runs during `graph build`, zero LLM:
     - Path patterns → `role: test|migration|example|script|fixture|generated`
     - AST decorators → `role: cli_command|route_handler|entrypoint|dto_model|interface|config`
     - Naming suffixes → `tags: [persistence, factory, retry, ...]`
     - Graph centrality (`fan_in`) → rank for LLM budget ordering; `tags += public_api` if high fan-in.
   - Output: one `symbol_intent` row per symbol, `source = "deterministic"`.

3. **Layer B — Budgeted LLM Pass**
   - `src/warden/analysis/services/intent_llm_pass.py` — optional enrichment:
     - Eligibility: ≥5 LOC, non-test, non-generated, ranked by centrality.
     - Input: `context_slicer` slice (~280 tokens) + Layer-A role + project purpose one-liner.
     - Output JSON: `{intent: str, responsibility_tags: list[str], confidence: float}`.
     - Cache key: `(fqn, body_hash)` stored in `symbol_intent.body_hash`.
     - Budget cap: `graph.intent.max_llm_symbols` (default 500 per build, configurable).
     - Fast tier only (Ollama/Groq).

4. **Layer C — Change Intent**
   - `src/warden/analysis/services/change_intent_service.py`:
     - Deterministic: parse `--diff` line ranges → intersect with `symbols.line_start/line_end` → touched symbols.
     - Conventional-commit parse (`fix(crosspass): ...` → `change_kind=fix, scope=crosspass`).
     - Optional LLM: for symbols with >N changed lines, old slice + new slice + commit msg → summary.
     - Append-only `change_intent` rows, keyed by `(symbol_id, commit_sha)`.

5. **MCP Tools**
   - `src/warden/mcp/tools/intent_tool.py` — `warden_intent {fqn}` → role, summary, tags, top symbols.
   - `src/warden/mcp/tools/change_history_tool.py` — `warden_change_history {fqn, n:3}`.
   - `src/warden/mcp/tools/shared_intent_tool.py` — `warden_shared_intent {query}` → FTS5 search.

6. **CI Policy Enforcement**
   - `pr_ci: cached_only` — skip Layer B entirely; serve Layer A + cached summaries from DB.
   - `main_ci: fast_only` — run Layer B for symbols whose `body_hash` changed since last build.

7. **Tests**
   - `tests/analysis/services/test_intent_classifier.py` — sample files, assert roles/tags.
   - `tests/analysis/services/test_change_intent.py` — mock git history, assert row insertion.

**Ordering rationale:** Depends on P1 (needs `symbols` table). Can parallel with P4 after P1 is done. Should precede P6 because `warden_task_context` is enriched with intent in the polished phase.

---

### P6 — Token-Context Tools + Routes + Polish
**Goal:** Complete the agent query surface, add framework-aware route nodes, and prepare the optional Kuzu backend scaffolding.

| | Detail |
|---|---|
| **Gaps closed** | Completes README §15 "Zero-Hallucination Audit Context" tool surface; framework-aware edges sharpen taint sources |
| **Effort** | 1–1.5 weeks (1 engineer) |
| **Risk** | Low |
| **Standalone value?** | **Yes** — agents get `impact`, `task_context`, `slice` tools; framework routes make web-app analysis precise |

**Deliverables:**

1. **MCP Tools**
   - `src/warden/mcp/tools/impact_tool.py` — `warden_impact {fqn, depth:3}` → reverse-traversal subgraph, test files flagged.
   - `src/warden/mcp/tools/task_context_tool.py` — `warden_task_context {files: [...], depth:2}` → merged subgraph + intent-enriched symbols.
   - `src/warden/mcp/tools/slice_tool.py` — `warden_slice {fqn}` → wraps `context_slicer.py`, returns ~280-token slice.

2. **Framework-Aware Route Nodes (codegraph-inspired)**
   - `src/warden/analysis/services/route_extractor.py` — detects Flask/FastAPI/Express/Django route decorators during build, emits `ROUTE` pseudo-symbols with edges `handles → handler_function`.
   - Enables query: "what handles POST /api/users?" as a 1-row lookup.
   - Sharpens taint-source mapping (routes are entrypoints).

3. **CLI Polish**
   - `src/warden/cli/commands/audit_context.py` — `--format markdown` exports from DB (replaces JSON-derived export).

4. **Optional Kuzu Scaffolding**
   - `src/warden/analysis/infrastructure/kuzu_graph_store.py` — stub implementing `GraphStore` ABC for the same logical model. Not wired by default.
   - `pyproject.toml` — `[graph-kuzu]` optional dependency group (empty or pointing to a chosen fork if stable).

5. **Tests**
   - Integration tests for each MCP tool against a sample repo.
   - Benchmark: `warden corpus eval --graph` measuring token/tool-call deltas (adopting codegraph methodology).

**Ordering rationale:** Depends on P1 (GraphStore), P3 (panel metadata in SARIF), P4 (routes need multi-language extractors for JS/TS frameworks), P5 (intent enriches `task_context`). This is the capstone phase.

---

## 4. Sequencing Rationale & Dependency Graph

```
P0 (Stop bleeding)
  │
  ▼
P1 (GraphStore) ─────────────────┬────────────────┐
  │                                │                │
  ▼                                ▼                ▼
P2 (Sync + CI)                   P3 (VerifierPanel) P4 (Multi-lang)
  │                                │                │
  └────────────┬───────────────────┘                │
               │                                    │
               ▼                                    ▼
             P5 (Intent) ◄──────────────────────────┘
               │
               ▼
             P6 (Tools + Polish)
```

### What MUST come first
- **P0 before everything:** G1 corrupts data on every scoped scan. Building a beautiful DB on top of a clobbered JSON is pointless.
- **P1 before P2-P6:** The SQLite schema is the foundation. All other phases add rows or queries; they do not replace the store.

### What can parallelize (small team allocation)
- **P2 and P3:** After P1 schema stabilizes (end of week 1 of P1), one engineer starts sync/CI (P2) while another starts the panel (P3). The panel's V2 angle needs graph queries (P1 done) but not incremental sync.
- **P4 and P5:** After P1, a third engineer (or the P2 engineer after P2 ships) can run language extractors (P4) and intent (P5) in parallel. Both write new rows into the same `symbols`/`edges`/`symbol_intent` tables.

### What's deferrable
- **Kuzu backend (P6):** Scaffolding only. No working implementation until a fork stabilizes.
- **Layer B LLM intent (P5):** Layer A alone ships value; Layer B is an overnight enrichment.
- **Route nodes (P6):** Framework detection already exists in taint packs; emitting ROUTE edges is a precision upgrade, not a blocker.

---

## 5. Small-Team Timeline (2–3 Engineers)

| Week | Engineer A (infra) | Engineer B (logic) | Engineer C (expand) |
|------|-------------------|-------------------|---------------------|
| 1 | P0 + P1 start (schema, ABC) | — | — |
| 2 | P1 finish (queries, CLI, tests) | P3 start (panel core, angles) | — |
| 3 | P2 (sync, CI workflows, action.yml) | P3 finish (pipeline integration, corpus gate) | P4 start (JS extractor) |
| 4 | P5 start (intent schema + Layer A) | P3 tests + review | P4 finish (Go, Java) |
| 5 | P5 finish (Layer B/C, MCP tools) | P4 review + assist | P6 start (routes, impact tool) |
| 6 | P6 finish (slice, task_context, polish) | Integration testing | Integration testing |
| 7 | Buffer / bugfix / corpus eval | Buffer / bugfix | Buffer / bugfix |

**Total:** 6–7 weeks to complete P0-P6 with 2–3 engineers, or **3–4 weeks to MVP (P0-P3)** with 2 engineers.

---

## 6. Risk Register & Mitigations

| Risk | Phase | Likelihood | Impact | Mitigation |
|------|-------|-----------|--------|------------|
| Schema churn forces migration | P1 | Medium | High | ABC interface insulates consumers; v1 schema designed with `symbol_intent`/`change_intent` columns预留 (nullable) so P5 is additive, not alter-table. |
| Panel agreement heuristics over-suppress TPs | P3 | Medium | High | Corpus A/B gate (`--panel`) blocks default-enable until `panel_f1 >= single_judge_f1`. Tiebreaker fail-safe keeps CRITICAL/HIGH findings visible when contested. |
| JS/TS tree-sitter queries miss edge cases | P4 | Medium | Medium | Existing AST cache already parses JS/TS; extractors are additive. Fallback: if extractor fails, symbol is omitted from graph (graceful degradation), not wrong. |
| CI cache miss on every PR (cold cache) | P2 | Low | Medium | Main-branch workflow populates cache continuously. `restore-keys` prefix fallback returns nearest older graph; sync self-heals from any base. Document `fetch-depth: 0` requirement. |
| Layer B LLM produces malformed JSON | P5 | Medium | Low | Strict JSON schema with `jsonschema` validation; retry up to 2× with temperature jitter; on failure, fall back to Layer A role + docstring (no crash). |
| Action Marketplace publishing blocked | P0 | Low | High | Issue #506 may need org admin. Fallback: document `uses: alperduzgun/warden-core@main` as primary install path until Marketplace listing is approved. |

---

## 7. Acceptance Gates (Per Phase)

| Phase | Gate |
|-------|------|
| P0 | Scoped scan no longer shrinks `.warden/intelligence/code_graph.json` below its pre-scan size. `pyproject.toml` version matches CHANGELOG header. |
| P1 | `warden graph build` completes on warden-core repo in <60s. `who_uses` query on `verify_findings_async` returns correct callers in <50ms. MCP `warden_query_symbol` reads from DB, not JSON. |
| P2 | `warden graph sync` after a 1-file commit completes in <5s and updates only that file's rows. CI cache hit + sync adds <10s wall-time to PR check. |
| P3 | `warden corpus eval --panel` shows panel FP rate < single-judge FP rate AND panel F1 ≥ single-judge F1 on `verify/corpus/`. CI mode runs panel without crashing when no smart-tier key is set. |
| P4 | JS/TS extractor produces non-empty `symbols`/`edges` for a sample Express app. Go/Java extractors produce valid FQNs for a sample module. |
| P5 | `warden_intent` on `src/warden/llm/config.py` returns a role and ≤150 tokens. `warden_change_history` returns last 3 commits for a frequently-changed symbol. PR CI runs with zero LLM calls. |
| P6 | `warden_impact` on `PipelineConfig` returns affected symbols grouped by file in ≤200 tokens. `warden_slice` returns ~280 tokens for a target function. |

---

## 8. Out of Scope (Explicitly Deferred)

These are real gaps (G8 partially, G5 fully) that are **not in this roadmap** to keep the team focused:

- **Vector search as default:** `semantic_search/` remains an optional extra (`pip install .[semantic]`). FTS5 on `graph_fts` handles "find code like this" for 90% of use cases without embeddings.
- **Full semantic call resolution (G5):** Cross-file ambiguous names are stored as `target_id = NULL` with `target_fqn_hint`. This makes ambiguity queryable and explicit, but does not solve it. True semantic resolution requires LSP or whole-program analysis — a future phase, not MVP.
- **Warden Hub community frames:** No third-party frame catalog exists yet. The registry scaffolding is in place; curation is a community/ops task, not an engineering roadmap item.
- **Published Rust wheel matrix:** The Rust extension is built via `setuptools-rust`. Building wheels for Linux/macOS/Windows is a packaging/CI task separate from the graph+verification architecture.
- **Visual graph export (dot/JSON):** Nice for debugging; not required for agent consumption.

---

## 9. Summary: Why This Order Wins

1. **P0 stops active damage.** Every day G1 is live, scoped scans destroy user trust.
2. **P1 creates the foundation.** SQLite + tree-sitter is the cheapest, most defensible store validated by the most popular tool in this space (codegraph).
3. **P2 makes CI real.** Without incremental sync + caching, CI rebuilds the graph on every PR — the "scan once" promise is broken in the environment users care about most.
4. **P3 makes FP resistance real.** The panel is the only design that (a) replaces the single judge, (b) runs in CI without smart-tier keys, and (c) learns from its own unanimous-FP outputs.
5. **P4-P6 expand the surface.** Languages, intent, and tools are high-value but ride on the P1-P3 foundation. A Python-only, Layer-A-intent, panel-guarded warden-core is already a better product than today's README promises.
