# Warden-Core Implementation Roadmap

**Date:** 2026-06-11 · **Sources:** `WCORE-SOLUTIONS.md` (G1-G9, GraphStore, VerifierPanel) + `WCORE-CODEGRAPH-INTENT.md` (3-layer intent, CI portability, codegraph validation) · **Target:** small team (1-3 devs), 12-16 weeks to gold-plated; 6 weeks to MVP.

---

## 0. The Hard Calls (positions first, rationale inline)

### SQLite over KuzuDB — default, not optional

**Decision:** tree-sitter + SQLite (stdlib `sqlite3`, WAL mode) as the sole `GraphStore` backend for v1. KuzuDB fork deferred to a `[graph-kuzu]` extra behind the `GraphStore` interface, gated on a stable fork emerging.

**Why:**
- KuzuDB archived Oct 2025; community forks (Vela, bighorn, LadybugDB) have not earned "safe default" status for an Apache-2.0 tool promising offline-first stability.
- codegraph (46.7k★, MIT, June 2026) independently validated tree-sitter + SQLite + WAL as the winning stack for exactly this use case.
- `sqlite3` is stdlib — zero new deps. Warden already vendors tree-sitter for 7 languages. The query surface (1-5 hop, depth-capped) fits recursive CTEs fine.
- The `GraphStore` interface (methods: `upsert_file`, `upsert_symbols`, `upsert_edges`, `query_callers`, `query_impact`, `search`) means a Kuzu backend can be added later without rework.

### Intent Layer — deterministic Layer A now, LLM Layer B deferred to Phase 6

**Decision:** Layer A (deterministic role classifier) ships with the graph build in Phase 1. Layer B (LLM symbol-intent summaries) is Phase 6 — after the structural graph is stable, incremental, and CI-cached. Layer C (change intent) ships with Phase 2 (incremental sync).

**Why:**
- Layer A is zero-cost: path patterns (`_TEST_PATH_PATTERNS`, `migrations/`, `examples/`), AST decorators, naming conventions, fan-in centrality — all available in the build pass. It alone answers "is this a test seeder or a banking handler" without LLM.
- Layer B needs a stable graph to compute centrality ranking and a CI cache story to avoid burning tokens on every PR. Building it before the graph is incremental means wasted re-computation.
- Layer C is pure git parsing (conventional-commit parse + diff→symbol mapping) — runs inside `warden graph sync`, zero LLM, append-only. No reason to wait.

### VerifierPanel — Phase 4, parallel to graph work

**Decision:** VerifierPanel ships as Phase 4, running in parallel with Phases 1-2 (graph). It does NOT block on the graph — it uses existing `GraphQueryService` evidence (extended from 3 to all gap types), but its primary value is prompt/evidence diversity on the existing finding set. Graph evidence sharpens it further when Phase 3 lands.

**Why:**
- G6 (verification off in CI, single judge with 0.5 fallback) is the most user-visible quality gap. Every CI run today ships unverified findings.
- The panel's V1/V2 verifiers (exploitability, reachability) work with existing taint paths and file-level signals. V3 (intent) reads `symbol_intent` when available, degrades to docstring + project purpose otherwise.
- Delaying VerifierPanel until after the graph is "complete" leaves the FP problem open for 4+ extra weeks.

### CI Cache Strategy — `cached_only` for PRs, `fast_only` for main

**Decision:**
- **PR checks:** `graph.intent: cached_only` — zero LLM calls. Layer A roles computed (free), Layer B summaries read from cached DB, Layer C git-parse (free). PR-new symbols get role + docstring, NULL intent summary.
- **Main/nightly:** `graph.intent: fast_only` — fast-tier LLM (Ollama/Groq) computes Layer B summaries for changed symbols. Cache saved under `actions/cache` keyed on `schema_version + OS + base_sha`.
- **VerifierPanel CI:** `ci: fast_only` — V1+V2 run (local/fast-tier, deterministic-ish), V3 skipped. Fixes G6 without burning smart-tier tokens in CI.

**Why:** PR checks must be fast, deterministic, and runnable on forks without secrets. Intent is *produced* where tokens are cheap (local, main) and *consumed* everywhere. This mirrors the existing Baseline Autopilot pattern.

### `warden graph build` decoupled from scan scope — non-negotiable

**Decision:** `PreAnalysisPhase` NEVER writes the project graph from a scoped scan. It reads the existing graph and updates rows only for files it parsed (by content_hash). `warden graph build` is the only path that creates/rebuilds the full graph.

**Why:** This is G1 — the single most critical wiring fix. A `--diff` scan of 3 files currently overwrites the entire project graph with 3 files' worth of data. Every downstream consumer (audit-context, MCP tools, verifier panel) silently serves garbage.

---

## 1. Phases — Build Order

### Phase 0: Stop the Bleeding (G1 fix + release hygiene)
**Effort:** 2-3 days · **Ships value standalone:** YES — immediately fixes graph clobbering and version confusion.

| Deliverable | File(s)/Module(s) | Gap |
|:---|:---|:---|
| Guard `IntelligenceSaver` writes: skip save when `scan_scope < project_files` (check scan path vs project root; if scoped, read-only mode) | `src/warden/analysis/application/pre_analysis_phase.py:583-588`, `src/warden/infrastructure/intelligence_saver.py` | **G1** |
| Add scope-aware merge: when full graph exists on disk and scan is partial, load existing graph, merge new nodes/edges for scanned files only, save merged result | `intelligence_saver.py` (new `merge_code_graph` method) | **G1** |
| Align version: `pyproject.toml` → `CHANGELOG.md` → `_version.py` — single source of truth | `pyproject.toml:7`, `docs/CHANGELOG.md`, `src/warden/_version.py` | **G7** |
| Publish Action to Marketplace: close issue #506, add `action.yml` metadata fields | `action.yml` | **G7** |

**Dependencies:** None. Can start immediately.
**Risk:** Low. The guard is a conditional check; merge is additive logic.

**Sequencing rationale:** G1 is the root cause of silent graph corruption. Every other phase that depends on graph quality (intent, verifier panel evidence, token-context tools) is meaningless if the graph gets wiped on every `--diff` scan. This must be first and must be verified with a test: scan one file, confirm graph.db still has all project symbols.

---

### Phase 1: GraphStore on SQLite (G3, G4)
**Effort:** 1.5-2 weeks · **Ships value standalone:** YES — replaces JSON blob with indexed, queryable DB; enables `warden graph build` and `warden_query_symbol` backed by SQL.

| Deliverable | File(s)/Module(s) | Gap |
|:---|:---|:---|
| `GraphStore` interface (ABC): `upsert_file`, `upsert_symbols`, `upsert_edges`, `delete_file`, `query_callers`, `query_callees`, `query_impact` (recursive CTE), `search` (FTS5), `get_status`, `export_json` | `src/warden/analysis/domain/graph_store.py` (new) | **G3, G4** |
| `SqliteGraphStore` implementation: schema (files, symbols, edges, graph_meta, graph_fts FTS5 virtual table), WAL mode, per-file transactions, indexes on `(name)`, `(file_id)`, `(target_id, relation)`, `(source_id, relation)` | `src/warden/infrastructure/sqlite_graph_store.py` (new) | **G3, G4** |
| Schema migration support: `graph_meta.schema_version` + `warden graph migrate` for future schema changes | `sqlite_graph_store.py` | future-proofing |
| Port `CodeGraph` query methods (`who_uses`, `get_dependency_chain`, `find_orphan_symbols`, `find_circular_deps`) to SQL equivalents behind the interface | `sqlite_graph_store.py` | **G4** |
| `warden graph build` CLI subcommand: Rust discovery enumerates all project files → tree-sitter parses → per-language extractors emit symbols + edges → write to SQLite. Python extractor is current `CodeGraphBuilder` logic; JS/TS/Go/Java extractors are mechanical (tree-sitter queries for `function_declaration`, `class_declaration`, `call_expression`, `import_statement` per grammar already vendored) | `src/warden/cli/commands/graph.py` (new), `src/warden/analysis/services/code_graph_builder.py` (refactored to emit to GraphStore) | **G2 partial, G3** |
| FTS5 virtual table: `graph_fts` over `fqn, name, docstring_head` — powers `warden_graph_search` with real search semantics | `sqlite_graph_store.py` | codegraph borrow |
| ROUTE nodes: framework-aware route extraction (Flask/FastAPI/Express decorators → `ROUTE` edge type) | `code_graph_builder.py` extensions | codegraph borrow |
| MCP adapter reads from SQLite instead of JSON blob; `audit_adapter.py` cache replaced with DB connection | `src/warden/mcp/adapters/audit_adapter.py` | **G4** |
| `IntelligenceSaver.save_code_graph` becomes a derived artifact: JSON export generated *from* the DB for `audit-context --format markdown` backward compat | `intelligence_saver.py` | **G4** |
| `warden graph status` CLI: prints head, symbol/edge counts, language breakdown, DB size, staleness | `src/warden/cli/commands/graph.py` | operational |
| Layer A deterministic role classifier: path patterns, AST decorators, naming conventions, fan-in centrality — computed during build, stored in `symbol_intent` table (schema from intent report §2.2, but Layer B columns NULL) | `src/warden/analysis/services/role_classifier.py` (new), `sqlite_graph_store.py` (symbol_intent table) | intent Layer A |

**Dependencies:** Phase 0 (G1 guard must be in place so existing scans don't fight with the new store).
**Risk:** Medium. The main risk is the `CodeGraphBuilder` refactor — extracting the Python-specific AST traversal logic into a pluggable extractor pattern. Mitigated by: keep the existing `CodeGraph` domain model as the in-memory intermediate; the `GraphStore` is a persistence layer, not a replacement for the domain.

**Key design decisions:**
- `CodeGraph` domain model stays as the in-memory representation during build. `GraphStore` is the persistence/query layer. `who_uses()` on `CodeGraph` is deprecated in favor of `graph_store.query_callers()`.
- Per-file transactions: `BEGIN; DELETE symbols+edges WHERE file_id=X; re-INSERT; COMMIT` — this is the incremental primitive.
- `target_id = NULL` with `target_fqn_hint` for unresolved cross-file calls — explicit "unresolved", queryable, better than today's silent ambiguity.

---

### Phase 2: Incremental Sync (G3)
**Effort:** 1 week · **Ships value standalone:** YES — `warden graph sync` brings the graph up to date in seconds instead of full rebuild.

| Deliverable | File(s)/Module(s) | Gap |
|:---|:---|:---|
| `warden graph sync` CLI: computes `git diff <stored_head>..HEAD` + untracked/modified, per changed file: delete-if-deleted or re-parse-if-hash-changed, re-resolve dangling edges (`UPDATE edges SET target_id=… WHERE target_id IS NULL AND target_fqn_hint IN (new names)`) | `src/warden/cli/commands/graph.py`, `sqlite_graph_store.py` | **G3** |
| Connect-time hash reconciliation: on MCP server start, compare stored file hashes vs disk, sync delta (codegraph borrow) | `src/warden/mcp/server.py` | staleness insurance |
| Hook integration: `warden graph sync` triggered by pre-commit hook, `warden scan --diff` pre-scan, MCP connect | `src/warden/cli/commands/scan.py` (pre-scan hook), `.pre-commit-config.yaml` | **G3** |
| `graph_meta.git_head` tracking: updated after every sync, used as CI self-heal anchor | `sqlite_graph_store.py` | CI portability |
| Layer C change intent (deterministic): diff→symbol mapping (join changed line ranges against `symbols.line_start/line_end`) + conventional-commit parse → `change_intent` rows. Zero LLM. | `src/warden/analysis/services/change_intent_tracker.py` (new), `sqlite_graph_store.py` (change_intent table) | intent Layer C |

**Dependencies:** Phase 1 (GraphStore + SQLite must exist).
**Risk:** Low. The git diff logic already exists in `--diff` mode. The sync algorithm is file-granular: a 1-file commit touches 1 file's rows.

---

### Phase 3: Multi-Language Extractors (G2, G5)
**Effort:** 2-3 weeks · **Ships value standalone:** YES (per language) — JS/TS extractor delivers the Tier-1 promise; Go/Java extend coverage.

| Deliverable | File(s)/Module(s) | Gap |
|:---|:---|:---|
| Extractor interface: `LanguageExtractor` ABC with `extract_symbols(ast_tree, file_path) -> list[SymbolNode]` and `extract_edges(ast_tree, symbols) -> list[SymbolEdge]` | `src/warden/analysis/services/extractors/base.py` (new) | G2 |
| JS/TS extractor: tree-sitter queries for `function_declaration`, `class_declaration`, `call_expression`, `import_statement`, `export_statement`, arrow functions, React components | `src/warden/analysis/services/extractors/javascript.py` (new) | **G2** (Tier-1 promise) |
| Go extractor: `func_declaration`, `type_declaration` (struct/interface), `call_expression`, `import_declaration` | `src/warden/analysis/services/extractors/go.py` (new) | **G2** |
| Java extractor: `class_declaration`, `method_declaration`, `method_invocation`, `import_declaration`, interface/extends/implements | `src/warden/analysis/services/extractors/java.py` (new) | **G2** |
| Refactor `CodeGraphBuilder` to dispatch to per-language extractors (Python extractor is current logic, wrapped) | `src/warden/analysis/services/code_graph_builder.py` | G2 |
| Resolution pass: within-file name→FQN, then cross-file via imports; unresolved → `target_fqn_hint` + `target_id=NULL` | `sqlite_graph_store.py` | **G5** |
| Optional LSP confirmation: `ChainValidation` async flips `lsp_confirmed` on CALLS edges when LSP available | `src/warden/lsp/audit_service.py` | **G5** |

**Dependencies:** Phase 1 (extractors write to GraphStore).
**Risk:** Medium-high for Go/Java extractors (tree-sitter grammar edge cases). Mitigated by: JS/TS first (highest user demand, best tree-sitter support), Go/Java can ship as "beta" with known gaps documented in gap report.

**Sequencing rationale:** Phase 3 is independent of Phase 2 (sync) — extractors write to the same GraphStore whether it's a full build or incremental. Can parallelize with Phase 4 (VerifierPanel). Phase 3 sharpens Phase 4's V2 reachability verifier (more languages = more graph evidence), but doesn't block it.

---

### Phase 4: VerifierPanel (G6, G9)
**Effort:** 2 weeks · **Ships value standalone:** YES — fixes CI verification gap and multi-angle FP rejection.

| Deliverable | File(s)/Module(s) | Gap |
|:---|:---|:---|
| `VerifierPanel` class: N independent verifiers, agreement rule, tiebreaker | `src/warden/analysis/services/verifier_panel.py` (new) | **G6** |
| V1 Exploitability verifier: `context_slicer` slice + taint path evidence, "is this actually dangerous?" prompt | `verifier_panel.py` | **G6** |
| V2 Reachability verifier: extended `GraphQueryService` evidence (callers, test-only flag, framework entry-point), "does this code even run?" prompt | `verifier_panel.py`, `src/warden/analysis/services/graph_query_service.py` (extend from 3 to all gap types) | **G6, G9** |
| V3 Intent verifier: reads `symbol_intent` (Layer A role + docstring_head; Layer B summary when available), project purpose, "is this appropriate for this project?" prompt | `verifier_panel.py` | **G6** |
| Agreement rule: 3/3 unanimous, 2/1 majority with confidence gate, 1/1/1 or UNCERTAIN → tiebreaker (smart-tier, sees all evidence + rationales, capped at 0.85 confidence) | `verifier_panel.py` | **G6** |
| Fail-safe by severity: CRITICAL/HIGH contested findings pass through with `panel_status: contested` (never silently dropped — fixes 0.5-fallback hole) | `verifier_panel.py` | **G6** |
| `ci: fast_only` mode: V1+V2 run on fast tier in CI, V3 skipped. Fixes G6 (verification was entirely disabled in CI) | `verifier_panel.py`, config extension | **G6** |
| Extend `GraphQueryService.VERIFIABLE_GAP_TYPES` from 3 to all structural finding types (broken_import, circular_dep, star_import, dynamic_import, dead_symbol) | `graph_query_service.py:23-29` | **G9** |
| Panel verdicts cached by `(finding_fingerprint, code_hash)` in existing verification cache | `verifier_panel.py` | cost control |
| Config knobs: `verification.panel.enabled`, `verifiers`, `agreement`, `ci`, `max_panel_findings` in `.warden/config.yaml` | `src/warden/config/` | operability |
| `corpus eval --panel`: A/B gate measuring panel F1 vs single-judge F1 on `verify/corpus/` | `src/warden/cli/commands/corpus.py` | quality gate |
| SARIF metadata: `properties.warden:panelVotes` on confirmed findings | `src/warden/reports/` | trust signal |
| Unanimous-FP auto-append to FP corpus (feeds `--auto-improve` learning loop) | `verifier_panel.py` | self-improvement |
| MCP tool `warden_verify_finding`: external agents submit claims for panel verification | `src/warden/mcp/` | agent integration |

**Dependencies:** None from graph phases (uses existing taint paths + file-level signals). Enhanced by Phase 3 (more graph evidence for V2) but not blocked.
**Risk:** Medium. The agreement rule and tiebreaker logic need careful testing. The `corpus eval --panel` A/B gate is the hard acceptance criterion: panel F1 ≥ single-judge F1 AND FP rate strictly lower. If not met, fall back to single judge with extended evidence.

**Sequencing rationale:** Phase 4 is the highest user-visible quality improvement. It can start in parallel with Phase 1 because it operates on the existing finding pipeline. The panel's V3 verifier gets sharper when `symbol_intent` (Phase 1 Layer A + Phase 6 Layer B) is available, but degrades gracefully to docstring + project purpose.

---

### Phase 5: Token-Context Tools (promise §2)
**Effort:** 1-2 weeks · **Ships value standalone:** YES — completes the "scan once, query forever" agent experience.

| Deliverable | File(s)/Module(s) | Gap |
|:---|:---|:---|
| `warden_impact` MCP tool: reverse-traversal subgraph (affected symbols grouped by file, test files flagged), SQL recursive CTE | `src/warden/mcp/adapters/audit_adapter.py`, `sqlite_graph_store.py` | promise §2 |
| `warden_task_context` MCP tool: merged subgraph around task files + `context_slicer` snippets for focal symbols | `audit_adapter.py` | promise §2 |
| `warden_slice` MCP tool: function body + caller/callee signatures + imports (~280 tokens) | `audit_adapter.py`, `src/warden/analysis/services/context_slicer.py` | promise §2 |
| `warden_intent` MCP tool: role, intent summary, tags, top symbols by centrality | `audit_adapter.py`, `sqlite_graph_store.py` | intent |
| `warden_change_history` MCP tool: last N change_intent rows for a symbol | `audit_adapter.py`, `sqlite_graph_store.py` | intent |
| `warden_shared_intent` MCP tool: FTS5 search over intent_summary + tags | `audit_adapter.py`, `sqlite_graph_store.py` | intent |
| `warden_task_context` enriched with roles + one-liners from `symbol_intent` | `audit_adapter.py` | intent |
| `audit-context` markdown export fed from SQLite (backward compat format) | `intelligence_saver.py` | operability |

**Dependencies:** Phase 1 (GraphStore), Phase 2 (incremental sync keeps it fresh). Intent tools need Phase 6 for Layer B summaries, but work with Layer A + docstrings until then.
**Risk:** Low. These are thin MCP adapters over SQL queries.

---

### Phase 6: Intent Layer — Layer B LLM Pass (intent report §2.1)
**Effort:** 1-2 weeks · **Ships value standalone:** YES — enriches graph with LLM-generated symbol intent summaries, cached forever.

| Deliverable | File(s)/Module(s) | Gap |
|:---|:---|:---|
| Layer B LLM symbol-intent pass: for eligible symbols (≥5 LOC, non-test, non-generated), ranked by centrality (Aider-style PageRank), capped by `graph.intent.max_llm_symbols`. Input: `context_slicer` slice (~280 tokens) + Layer A role + project purpose. Output: `{intent, responsibility_tags, confidence}` (~50 tokens). Cache key = `(fqn, body_hash)`. | `src/warden/analysis/services/intent_enricher.py` (new) | intent |
| Fast-tier-only execution (Ollama/Groq): never smart-tier for bulk intent | `intent_enricher.py` | cost control |
| `warden graph enrich` CLI: triggers Layer B pass (also runs inside `warden graph build` when `--with-intent` flag set) | `src/warden/cli/commands/graph.py` | operability |
| `symbol_intent` table updates: `source='hybrid'`, `model`, `computed_at` fields populated | `sqlite_graph_store.py` | intent |
| CI integration: `main_ci: fast_only` — main-branch/nightly builds may spend fast-tier tokens to keep intent fresh | `action.yml` extension | CI portability |
| Acceptance gate: intent queries answer "what is X for?", "why did X change?", "which symbols share responsibility?" in ≤200 tokens with zero file reads | `warden corpus eval --intent` (new) | quality gate |

**Dependencies:** Phase 1 (GraphStore + Layer A roles), Phase 2 (incremental sync invalidates by body_hash). Phase 5 (MCP tools to surface intent).
**Risk:** Low. Layer B is optional enrichment — the system works without it (Layer A + docstring fallback). The budget cap (`max_llm_symbols`) prevents runaway costs.

---

### Phase 7: CI Portability (intent report §3)
**Effort:** 1 week · **Ships value standalone:** YES — makes graph + intent work identically on CI runners.

| Deliverable | File(s)/Module(s) | Gap |
|:---|:---|:---|
| `actions/cache` step in `action.yml`: restore `.warden/intelligence/graph.db` keyed on `schema_version + OS + base_sha` | `action.yml` | CI cache |
| `warden graph sync --base` in CI: restores cached DB, syncs PR delta (seconds) or full build on cache miss | `action.yml` | CI portability |
| Main-branch graph workflow: `push: main` or nightly runs `warden graph build --with-intent` + saves cache | `.github/workflows/warden-graph.yml` (new) | CI portability |
| `graph.intent` policy knobs: `local: hybrid`, `main_ci: fast_only`, `pr_ci: cached_only` | `src/warden/config/` | CI policy |
| `--diff` + graph sync unification: one git diff computation feeds scan + graph sync + change_intent | `src/warden/cli/commands/scan.py` | efficiency |
| `warden graph status` output in CI logs: head, counts, intent coverage %, staleness, build/sync wall-time | `action.yml` | observability |

**Dependencies:** Phase 1 (GraphStore), Phase 2 (sync), Phase 6 (intent policy).
**Risk:** Low. GitHub Actions cache is well-understood. The self-heal anchor (`graph_meta.git_head`) handles stale caches gracefully.

---

## 2. Sequencing — What Must Come First, What Parallelizes

```
Week  1     2     3     4     5     6     7     8     9    10    11    12
      ├─P0──┤
            ├─────P1──────────┤
                  │           ├─────P2──────┤
                  │                         ├─────P3──────────────┤
      ├───────────P4 (parallel)─────────────┤
                                                ├─P5──┤
                                                      ├─P6──────┤
                                                            ├─P7──┤
```

**Critical path:** P0 → P1 → P2 → P6 → P7 (graph build → incremental sync → intent enrichment → CI portability).

**Parallel track:** P4 (VerifierPanel) runs alongside P0-P2, independent of graph infrastructure.

**What can parallelize:**
- P4 starts immediately after P0 (needs no graph; uses existing taint/file signals)
- P3 (multi-language extractors) starts after P1 (needs GraphStore), can run alongside P2
- P5 (token-context tools) starts after P1, can run alongside P2/P3
- P6 (intent Layer B) starts after P2 (needs incremental sync for body_hash invalidation)
- P7 (CI portability) starts after P2, can run alongside P6

**What MUST come first:**
- P0 before everything — G1 graph clobber fix is the foundation
- P1 before P2, P3, P5, P6, P7 — GraphStore is the storage primitive
- P2 before P6, P7 — incremental sync is the invalidation primitive

**What's deferrable (post-MVP):**
- P3 Go/Java extractors (JS/TS is the priority; Go/Java can wait)
- P5 `warden_shared_intent` (FTS5 search over intent — nice-to-have)
- P6 Layer B LLM pass (Layer A + docstrings give useful answers)
- P7 main-branch nightly workflow (manual `warden graph build` works locally)

---

## 3. MVP Cut Line — Smallest Set That Delivers the Core Promise

**The core promise:** "Scan once, query forever. Token-efficient. FP-resistant."

**MVP = Phases 0 + 1 + 2 + 4 (partial):**

| Phase | What it delivers for MVP |
|:---|:---|
| **P0** | Graph no longer clobbers on scoped scans. Version aligned. |
| **P1** | SQLite GraphStore with Python extractor. `warden graph build` creates project-wide indexed graph. `warden_query_symbol` works on SQL. FTS5 search. Layer A roles. |
| **P2** | `warden graph sync` brings graph up to date in seconds. Layer C change intent (deterministic, zero LLM). Pre-commit hook integration. |
| **P4 (partial)** | VerifierPanel with V1+V2 verifiers (exploitability + reachability). `ci: fast_only` mode. Fixes the 0.5-fallback hole. `GraphQueryService` extended beyond 3 gap types. |

**MVP delivers:**
- **Scan once, query forever:** `warden graph build` creates a persistent SQLite DB. `warden graph sync` keeps it fresh. MCP tools query it.
- **Token-efficient:** `warden_query_symbol`, `warden_impact` return structured results in ≤100 tokens instead of full-file reads.
- **FP-resistant:** VerifierPanel replaces single judge. CI mode runs V1+V2 instead of disabling verification entirely.
- **Incremental:** File-hash-based invalidation. 1-file commit touches 1 file's rows.

**MVP does NOT deliver (gold-plating):**
- Multi-language extractors beyond Python (P3)
- LLM intent summaries (P6)
- Full MCP tool suite — `warden_slice`, `warden_task_context`, `warden_intent`, `warden_change_history` (P5)
- CI cache automation (P7)
- KuzuDB optional backend

**MVP timeline:** ~6 weeks for 1-2 devs.
**MVP acceptance criteria:**
1. `warden graph build` on warden-core itself produces a graph with >90% symbol coverage
2. `warden scan --diff` on a 3-file change does NOT reduce graph symbol count
3. `warden_query_symbol who_uses <fqn>` returns results in <100ms
4. VerifierPanel F1 ≥ single-judge F1 on `verify/corpus/` AND FP rate strictly lower
5. CI PR check with `ci: fast_only` runs verification (was disabled before)

---

## 4. Risk Register

| Risk | Severity | Mitigation |
|:---|:---|:---|
| G1 guard logic has edge cases (symlinks, monorepo subpackages, nested git repos) | Medium | Test matrix: warden-core self-scan, a sample monorepo, a single-file scan |
| `CodeGraphBuilder` refactor breaks existing Python graph quality | High | `warden corpus eval verify/corpus/ --fast` must pass before and after refactor; keep `CodeGraph` domain model as intermediate |
| JS/TS extractor tree-sitter grammar gaps (e.g., dynamic imports, re-exports) | Medium | Start with top-80% constructs; document known gaps in gap report; LSP confirmation as follow-up |
| VerifierPanel agreement rule too aggressive (suppresses real findings) | Medium | `corpus eval --panel` A/B gate; start with `agreement: majority` (not unanimous); `max_panel_findings: 50` budget cap |
| SQLite WAL concurrent access from MCP server + CLI + pre-commit hook | Low | WAL mode supports concurrent readers; single writer with immediate transaction timeout |
| GitHub Actions cache eviction (10 GB/repo limit) | Low | `graph.db` for 5k-file repo is ~tens of MB; `restore-keys` prefix fallback handles partial eviction |
| Layer B LLM intent pass burns too many tokens on large repos | Low | `max_llm_symbols` budget cap; centrality ranking ensures high-value symbols first; fast-tier only (Ollama ≈ free) |

---

## 5. Gap-to-Phase Mapping

| Gap | Phase | Status |
|:---|:---|:---|
| G1 — Scoped scans clobber project graph | P0 | Primary fix |
| G2 — Symbol graph is Python-only | P1 (partial: Python on SQLite), P3 (full: JS/TS/Go/Java) | Split |
| G3 — No incremental graph maintenance | P2 | Primary fix |
| G4 — Graph queries don't scale, persistence is JSON | P1 | Primary fix |
| G5 — CALLS edges are name-resolved, not semantically resolved | P3 (resolution pass + LSP confirmation) | Addressed |
| G6 — Verification is single judge, off in CI | P4 | Primary fix |
| G7 — Release/distribution hygiene | P0 | Addressed |
| G8 — Memory/brain features thin or optional | Out of scope (future) | Deferred |
| G9 — GraphQueryService serves only 3 finding types | P4 (extend to all types) | Addressed |

---

## 6. Effort Summary

| Phase | Effort | Cumulative (weeks) |
|:---|:---|:---|
| P0 — Stop the bleeding | 2-3 days | 0.5 |
| P1 — GraphStore on SQLite | 1.5-2 weeks | 2.5 |
| P2 — Incremental sync | 1 week | 3.5 |
| P3 — Multi-language extractors | 2-3 weeks | 6 (parallel) |
| P4 — VerifierPanel | 2 weeks | 6 (parallel) |
| P5 — Token-context tools | 1-2 weeks | 8 |
| P6 — Intent Layer B | 1-2 weeks | 10 |
| P7 — CI portability | 1 week | 11 |

**MVP (P0+P1+P2+P4partial):** ~6 weeks, 1-2 devs.
**Full (P0-P7):** ~12 weeks, 1-2 devs with parallelization.
**Gold-plated (P0-P7 + P8 deferred items):** 16+ weeks.

---

## 7. Deferred (Post-Phase-7)

These are valuable but not on the critical path:

- **KuzuDB optional backend** — behind `GraphStore` interface, gated on a stable fork emerging. `pip install warden-core[graph-kuzu]`.
- **G8 memory/brain** — vector search integration (existing `semantic_search/`), knowledge graph "facts" beyond `MemoryManager` key-value, Warden Hub catalog.
- **`warden graph export --dot/--json`** — visualization for dependency exploration.
- **Graph benchmark suite** — codegraph-style token/tool-call deltas on real question sets, CI-verifiable.
- **Kotlin/Dart/Swift/C/Ruby/PHP extractors** — currently regex-only; tree-sitter grammars exist for some.
- **`--diff` rename path mismatch** (issue #522) — important but orthogonal to graph work.
