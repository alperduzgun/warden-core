# Warden-Core: Converged Implementation Roadmap

**Date:** 2026-06-11 · **Reconciled from:** ROADMAP-OPENCODE.md, ROADMAP-GEMINI.md, ROADMAP-KIMI.md · **Target:** 2 engineers, 4-5 weeks to MVP, 8-9 weeks to full.

---

## 1. Consensus Core (Locked — All Three Agree)

These decisions are settled. No re-litigation.

1. **SQLite default, KuzuDB deferred.** tree-sitter + SQLite (stdlib, WAL mode, FTS5) as the sole `GraphStore` backend. KuzuDB fork behind `[graph-kuzu]` extra, gated on a stable fork. codegraph (46.7k★) independently validates this stack.

2. **Intent Layer A (deterministic) ships in MVP; Layer B (LLM) deferred.** Path patterns, AST decorators, naming conventions, fan-in centrality — zero LLM cost, runs in `graph build`. Layer B (budgeted fast-tier LLM pass, cached by body_hash) is post-MVP enrichment.

3. **CI strategy: `cached_only` PRs, `fast_only` main.** PR checks never call smart-tier LLM. Intent is produced where tokens are cheap (local, main), consumed everywhere. Mirrors existing baseline-autopilot pattern.

4. **`warden graph build` decoupled from scan scope.** `PreAnalysisPhase` NEVER writes the project graph from a scoped scan. Reads existing graph, updates only parsed files by content_hash. This is the G1 fix — the single most critical wiring bug.

5. **GraphStore interface (ABC) insulates from backend swaps.** All phases add rows/queries behind this interface. Kuzu backend later is an implementation detail, not a rework.

---

## 2. Resolved Differences

### 2.1 VerifierPanel: Phase 3 (before multi-language extractors)

| Roadmap | Position |
|:---|:---|
| OPENCODE | Phase 4 (after multi-language) |
| GEMINI | Phase 4 (after multi-language) |
| KIMI | **Phase 3 (immediately after GraphStore + sync)** |

**Concession:** OPENCODE and GEMINI both place VerifierPanel at Phase 4, arguing multi-language extractors are independent and can run in parallel. OPENCODE explicitly argues the panel can start after P0, running alongside graph work.

**Resolution: KIMI wins. VerifierPanel = Phase 3.**

Justification: G6 (verification off in CI, single judge with 0.5 fallback) is the most user-visible quality gap. Every CI run today ships unverified findings. The panel works with existing taint paths and file-level signals — it does NOT need multi-language graph evidence to deliver value. V1 (exploitability) uses taint paths. V2 (reachability) uses existing Python graph + test flags. V3 (intent) reads Layer A roles from Phase 1. Putting it at Phase 3 means the FP fix lands at week 5 instead of week 7. The panel's V2 gets sharper when Phase 4 multi-language extractors land, but doesn't block on them.

### 2.2 MVP Cut Line: Phases 0-3

| Roadmap | MVP scope | Timeline |
|:---|:---|:---|
| OPENCODE | P0+P1+P2+P4(partial) | ~6 weeks, 1-2 devs |
| GEMINI | P0-P4 (implied) | ~8.5 weeks |
| KIMI | P0+P1+P2+P3 | ~3-4 weeks, 2-3 eng |

**Concession:** OPENCODE's MVP includes partial P4 (multi-language extractors), which broadens the deliverable but delays the FP fix. GEMINI's implied MVP is too large (includes multi-language).

**Resolution: KIMI wins. MVP = P0+P1+P2+P3.**

Justification: The four core promises are:
- "Scan once, query forever" → P1 (SQLite GraphStore) + P2 (incremental sync)
- "Token-efficient" → P1 (DB-backed queries replace O(E) Python scans)
- "FP-resistant" → P3 (VerifierPanel with `ci: fast_only` — FP filter finally runs in CI)
- "Project-wide graph survives scoped scans" → P0 (G1 fix) + P1 (DB architecture)

Multi-language extractors (Phase 4) are high-value but not part of the core architectural promise. A Python-only, panel-guarded, incrementally-synced warden-core is already a better product than today's README promises. Ship this first, expand later.

### 2.3 Layer C (Change Intent): Phase 2 (with sync)

| Roadmap | Placement |
|:---|:---|
| OPENCODE | **Phase 2** (with incremental sync) |
| GEMINI | Phase 5 (all intent together) |
| KIMI | Phase 5 (Intent phase) |

**Concession:** GEMINI and KIMI bundle Layer C with the full intent phase for organizational cleanliness — all intent work in one place.

**Resolution: OPENCODE wins. Layer C = Phase 2.**

Justification: Layer C is pure git parsing (conventional-commit parse + diff→symbol mapping). Zero LLM. It runs inside `warden graph sync` because it consumes the same `git diff` output that sync already computes. Deferring it to Phase 5 means either: (a) re-running the git diff computation a second time, or (b) storing intermediate state for no reason. It's ~50 lines of code that lands naturally in the sync phase. Organizational tidiness doesn't justify re-computing work.

### 2.4 CI Portability: Merged into Phase 2

| Roadmap | Placement |
|:---|:---|
| OPENCODE | Separate Phase 7 |
| GEMINI | **Merged into Phase 2** |
| KIMI | **Merged into Phase 2** |

**Concession:** OPENCODE argues CI portability is a distinct concern (actions/cache steps, main-branch workflow, policy knobs). True, but...

**Resolution: GEMINI and KIMI win. CI portability = Phase 2.**

Justification: The `actions/cache` steps and `warden graph sync --base` in CI are ~30 lines of YAML and directly depend on the sync logic. The main-branch workflow (`warden-graph-main.yml`) is a 15-line workflow file. These don't warrant a separate phase. The `graph.intent` policy knobs (`cached_only`, `fast_only`) are config enums that should ship with the sync feature, not 4 weeks later. Making CI work is part of making sync work.

### 2.5 Token-Context Tools: Consolidated into Phase 6 (Intent + Tools + Polish)

| Roadmap | Placement |
|:---|:---|
| OPENCODE | Separate Phase 5 (tools) + Phase 6 (intent Layer B) + Phase 7 (CI) |
| GEMINI | Phase 5 (all intent + tools) |
| KIMI | Phase 6 (tools + routes + polish) |

**Resolution: Consolidate. Intent Layer B + token-context tools + routes = Phase 6.**

Justification: These are all "enrichment" features that ride on the P1-P3 foundation. `warden_impact`, `warden_slice`, `warden_intent` are thin MCP adapters (~50-100 lines each). Layer B is an optional LLM pass. Route nodes are framework-aware edge extraction. None warrants its own phase. Shipping them together in one focused sprint is more efficient than three separate 1-week phases with context-switching overhead.

### 2.6 Effort Estimates: Reconciled

| Roadmap | Full estimate | MVP estimate | Team assumption |
|:---|:---|:---|:---|
| OPENCODE | 12 weeks | 6 weeks | 1-2 devs |
| GEMINI | ~10 weeks | ~8.5 weeks | Not specified |
| KIMI | 6-7 weeks | 3-4 weeks | 2-3 engineers |

**Resolution: 8-9 weeks full, 4-5 weeks MVP, 2 engineers.**

Justification: OPENCODE is pessimistic (1-2 devs, conservative estimates). KIMI is optimistic (3 engineers, aggressive parallelization). Reality for 2 engineers:
- P0: 3 days (one engineer)
- P1: 1.5 weeks (critical path, one engineer)
- P2: 1 week (one engineer; can overlap with P1 final days)
- P3: 2 weeks (one engineer; can start mid-P2)
- P4: 2 weeks (both engineers; one on JS/TS, one on Go/Java)
- P5: 1 week (one engineer)
- P6: 1.5 weeks (both engineers)

P3 and P4 can partially overlap (P3 starts when P1 is done, P4 starts when P2 is done). P5 and P6 can overlap. Net: ~4.5 weeks to MVP, ~8.5 weeks to full. Add 1 week buffer → 4-5 weeks MVP, 8-9 weeks full.

---

## 3. Converged Phased Roadmap

### Phase 0: Stop the Bleeding
**Goal:** Fix the G1 graph-clobber bug and release hygiene issues. Must be first — every downstream phase is meaningless if scoped scans destroy the graph.

| Deliverable | File(s) | Gap |
|:---|:---|:---|
| Guard `IntelligenceSaver` writes: skip/merge when scan scope < project | `pre_analysis_phase.py:583-588`, `intelligence_saver.py` | **G1** |
| Scope-aware merge: load existing graph, merge new nodes for scanned files, save merged | `intelligence_saver.py` (new `merge_code_graph` method) | **G1** |
| Align version: `pyproject.toml` ↔ `CHANGELOG.md` ↔ `_version.py` | `pyproject.toml:7`, `docs/CHANGELOG.md` | **G7** |
| Publish Action to Marketplace (issue #506) | `action.yml` | **G7** |

**Effort:** 3 days · **Risk:** Low · **Standalone value:** YES — stops silent data loss immediately.
**Dependencies:** None.

---

### Phase 1: GraphStore on SQLite
**Goal:** Replace JSON blob with indexed, persistent SQLite DB. Decouple graph lifetime from scan scope.

| Deliverable | File(s) | Gap |
|:---|:---|:---|
| `GraphStore` ABC: `build`, `sync`, `who_uses`, `callers`, `callees`, `impact`, `search`, `status` | `src/warden/analysis/domain/graph_store.py` (new) | **G3, G4** |
| `SqliteGraphStore` implementation: WAL mode, schema (files, symbols, edges, graph_meta, graph_fts FTS5), indexes | `src/warden/infrastructure/sqlite_graph_store.py` (new) | **G3, G4** |
| Schema migration support: `graph_meta.schema_version` + versioned SQL files | `sqlite_graph_store.py`, `schema/v1.sql` | future-proofing |
| Port `CodeGraph` query methods to SQL (recursive CTE for impact, FTS5 for search) | `sqlite_graph_store.py`, `queries.py` (new) | **G4** |
| `warden graph build` CLI: full project parse, Python extractor first, writes to SQLite | `src/warden/cli/commands/graph.py` (new) | **G2 partial** |
| FTS5 virtual table over `fqn, name, docstring_head` | `sqlite_graph_store.py` | codegraph borrow |
| MCP adapter reads from SQLite, not JSON | `src/warden/mcp/adapters/audit_adapter.py` | **G4** |
| `IntelligenceSaver` becomes derived artifact: JSON export FROM DB for backward compat | `intelligence_saver.py` | **G4** |
| `warden graph status` CLI: counts, head, staleness, DB size | `src/warden/cli/commands/graph.py` | operational |
| Layer A deterministic role classifier: path patterns, AST decorators, naming, centrality → `symbol_intent` table | `src/warden/analysis/services/role_classifier.py` (new) | intent Layer A |
| Domain model preservation: `CodeGraph`, `SymbolNode`, `SymbolEdge` kept as in-memory models; persistence moves to `GraphStore` | `code_graph.py` | architecture |

**Effort:** 1.5 weeks · **Risk:** Medium (CodeGraphBuilder refactor) · **Standalone value:** YES — queries are instant and reliable.
**Dependencies:** Phase 0 (G1 guard in place).
**Acceptance:** `warden graph build` on warden-core completes in <60s. `who_uses` on `verify_findings_async` returns callers in <50ms.

---

### Phase 2: Incremental Sync + CI Portability
**Goal:** Graph updates in seconds for typical PR diffs. CI behaves identically to local.

| Deliverable | File(s) | Gap |
|:---|:---|:---|
| `warden graph sync` CLI: git diff + hash reconciliation + per-file re-parse + dangling-edge healing | `src/warden/cli/commands/graph.py`, `sqlite_graph_store.py` | **G3** |
| Connect-time hash reconciliation for MCP server startup | `src/warden/mcp/server.py` | staleness |
| Hook integration: pre-scan sync for `--diff`, pre-commit hook | `src/warden/cli/commands/scan.py` | **G3** |
| `graph_meta.git_head` tracking: updated after every sync | `sqlite_graph_store.py` | CI anchor |
| Layer C change intent: diff→symbol mapping + conventional-commit parse → `change_intent` rows. Zero LLM. | `src/warden/analysis/services/change_intent_tracker.py` (new) | intent Layer C |
| `actions/cache` step in `action.yml`: restore graph.db keyed on schema+OS+base SHA | `action.yml` | CI cache |
| Main-branch workflow: `push: main` / nightly → `warden graph build` → cache save | `.github/workflows/warden-graph-main.yml` (new) | CI portability |
| `graph.intent` policy knobs: `local: hybrid`, `main_ci: fast_only`, `pr_ci: cached_only` | `src/warden/config/` | CI policy |
| `--diff` + graph sync unification: one git diff feeds scan + sync + change_intent | `scan.py` | efficiency |

**Effort:** 1 week · **Risk:** Low · **Standalone value:** YES — CI runs go from "full rebuild" to "5-second sync".
**Dependencies:** Phase 1 (GraphStore schema).
**Acceptance:** `warden graph sync` after 1-file commit completes in <5s. CI cache hit + sync adds <10s to PR check.

---

### Phase 3: VerifierPanel (FP-Killer)
**Goal:** Replace single LLM judge with independent multi-angle verifiers. Enable FP filtering in CI.

| Deliverable | File(s) | Gap |
|:---|:---|:---|
| `VerifierPanel` class: N independent verifiers, agreement rule, tiebreaker | `src/warden/analysis/services/verifier_panel.py` (new) | **G6** |
| V1 Exploitability: context_slicer slice + taint path, fast tier | `verifier_panel.py` | **G6** |
| V2 Reachability: graph evidence (callers, test-only, entry-point), fast tier | `verifier_panel.py` | **G6, G9** |
| V3 Intent: project purpose + Layer A role + suppression history, smart tier | `verifier_panel.py` | **G6** |
| Agreement rule: 3/3 unanimous, 2/1 majority + confidence gate, contested → tiebreaker (smart-tier, capped 0.85) | `verifier_panel.py` | **G6** |
| Fail-safe: CRITICAL/HIGH contested pass through as `panel_status: contested`, never silently dropped | `verifier_panel.py` | **G6** |
| `ci: fast_only` mode: V1+V2 in CI, V3 skipped. Fixes G6. | `verifier_panel.py`, config | **G6** |
| Extend `GraphQueryService` from 3 gap types to all structural finding types | `graph_query_service.py:23-29` | **G9** |
| Panel verdicts cached by `(finding_fingerprint, code_hash)` | `verifier_panel.py` | cost control |
| Config knobs in `.warden/config.yaml`: `verification.panel.*` | `src/warden/config/` | operability |
| `corpus eval --panel`: A/B gate (panel F1 ≥ single-judge F1 AND FP rate strictly lower) | `src/warden/cli/commands/corpus.py` | quality gate |
| SARIF `properties.warden:panelVotes` on confirmed findings | `src/warden/reports/` | trust signal |
| Unanimous-FP auto-append to FP corpus (feeds `--auto-improve`) | `verifier_panel.py` | self-improvement |
| MCP tool `warden_verify_finding` for external agent claims | `src/warden/mcp/` | agent integration |

**Effort:** 2 weeks · **Risk:** Medium-High (prompt robustness on local models) · **Standalone value:** YES — FP rate drops, CI finally runs the filter.
**Dependencies:** Phase 1 (GraphStore for V2 evidence). Enhanced by Phase 4 (more languages) but not blocked.
**Acceptance:** `corpus eval --panel` shows panel FP rate < single-judge FP rate AND panel F1 ≥ single-judge F1. CI mode runs panel without crashing when no smart-tier key is set.

---

### Phase 4: Multi-Language Extractors
**Goal:** Deliver on Tier-1 JS/TS and Tier-2 Go/Java AST promises.

| Deliverable | File(s) | Gap |
|:---|:---|:---|
| `LanguageExtractor` ABC: `extract(file_path, ast_tree) -> (symbols, edges)` | `src/warden/analysis/services/extractors/base.py` (new) | G2 |
| Python extractor: refactored from `code_graph_builder.py` | `extractors/python.py` (new) | G2 |
| JS/TS extractor: function/class/call/import/export, arrow functions, React components | `extractors/javascript.py` (new) | **G2** (Tier-1) |
| Go extractor: func/type/call/import, package-level resolution | `extractors/go.py` (new) | **G2** |
| Java extractor: class/method/invocation/import, interface/extends | `extractors/java.py` (new) | **G2** |
| `CodeGraphBuilder` refactored to dispatch to per-language extractors | `code_graph_builder.py` | G2 |
| Resolution pass: within-file name→FQN, cross-file via imports; unresolved → `target_fqn_hint` + `target_id=NULL` | `sqlite_graph_store.py` | **G5** |
| Optional LSP confirmation: async `lsp_confirmed` flip on CALLS edges | `src/warden/lsp/audit_service.py` | **G5** |

**Effort:** 2-3 weeks · **Risk:** Medium (JS/TS tree-sitter edge cases) · **Standalone value:** YES — JS/TS teams get full audit context.
**Dependencies:** Phase 1 (GraphStore to write into).
**Acceptance:** JS/TS extractor produces non-empty symbols/edges for sample Express app. Go/Java extractors produce valid FQNs.

---

### Phase 5: Intent Layer B (LLM Enrichment)
**Goal:** Enrich graph with LLM-generated symbol intent summaries, cached forever.

| Deliverable | File(s) | Gap |
|:---|:---|:---|
| Layer B LLM pass: eligible symbols (≥5 LOC, non-test), centrality-ranked, fast-tier only, cached by `(fqn, body_hash)` | `src/warden/analysis/services/intent_enricher.py` (new) | intent |
| `warden graph enrich` CLI: triggers Layer B pass (also `--with-intent` on `graph build`) | `src/warden/cli/commands/graph.py` | operability |
| `symbol_intent` table updates: `source='hybrid'`, `model`, `computed_at` | `sqlite_graph_store.py` | intent |
| CI integration: `main_ci: fast_only` runs Layer B on changed symbols | `action.yml` | CI policy |
| Acceptance: intent queries answer in ≤200 tokens with zero file reads | `warden corpus eval --intent` | quality gate |

**Effort:** 1-1.5 weeks · **Risk:** Low (Layer A + docstring fallback if Layer B fails) · **Standalone value:** YES — enriches agent experience.
**Dependencies:** Phase 1 (GraphStore + Layer A), Phase 2 (sync invalidates by body_hash).

---

### Phase 6: Token-Context Tools + Routes + Polish
**Goal:** Complete the agent query surface and framework-aware analysis.

| Deliverable | File(s) | Gap |
|:---|:---|:---|
| `warden_impact` MCP tool: reverse-traversal subgraph, SQL recursive CTE | `src/warden/mcp/adapters/audit_adapter.py` | promise §2 |
| `warden_task_context` MCP tool: merged subgraph + intent-enriched symbols | `audit_adapter.py` | promise §2 |
| `warden_slice` MCP tool: function body + caller/callee signatures (~280 tokens) | `audit_adapter.py`, `context_slicer.py` | promise §2 |
| `warden_intent` MCP tool: role, summary, tags, top symbols by centrality | `audit_adapter.py` | intent |
| `warden_change_history` MCP tool: last N change_intent rows | `audit_adapter.py` | intent |
| `warden_shared_intent` MCP tool: FTS5 search over intent_summary + tags | `audit_adapter.py` | intent |
| Framework-aware route nodes: Flask/FastAPI/Express/Django route decorators → `ROUTE` edges | `src/warden/analysis/services/route_extractor.py` (new) | codegraph borrow |
| `audit-context` markdown export from DB (backward compat) | `intelligence_saver.py` | operability |
| Optional Kuzu scaffolding: stub `GraphStore` impl, `[graph-kuzu]` extra | `kuzu_graph_store.py` (new) | future |
| Graph benchmark: `warden corpus eval --graph` measuring token/tool-call deltas | `src/warden/benchmark/` | validation |

**Effort:** 1.5 weeks · **Risk:** Low · **Standalone value:** YES — completes the "scan once, query forever" experience.
**Dependencies:** Phase 1 (GraphStore), Phase 5 (intent enriches task_context).

---

## 4. Sequencing & Parallelization

```
Week  1     2     3     4     5     6     7     8     9
      ├P0──┤
           ├──P1───────┤
                 ├P2───┤
                 ├────────P3──────────┤
                       ├──P4──────────┤
                                    ├P5──┤
                                    ├─P6─────┤
```

**Critical path:** P0 → P1 → P2 → P5 → P6 (graph build → sync → intent enrichment → tools).

**Parallel tracks (2 engineers):**
- **Engineer A (infra):** P0 → P1 → P2 → P5 → P6
- **Engineer B (logic):** P1 (assist final days) → P3 → P4 → P6 (assist)

**What MUST come first:**
- P0 before everything — G1 is active data corruption
- P1 before P2-P6 — SQLite schema is the foundation
- P2 before P3 — panel's CI mode needs sync to work (graph pre-built, synced per PR)
- P1 before P4 — extractors write to GraphStore

**What can parallelize:**
- P3 starts mid-P2 (panel works locally first, CI mode added when sync lands)
- P4 starts after P1 (extractors independent of sync)
- P5 and P6 can overlap (both are additive to the graph)

**What's deferrable (post-full):**
- KuzuDB optional backend (fork stability TBD)
- Kotlin/Dart/Swift/C/Ruby/PHP extractors
- Vector search integration (`semantic_search/` remains optional extra)
- `--diff` rename path mismatch (issue #522)
- Warden Hub community frame catalog

---

## 5. MVP Cut Line

**MVP = Phases 0 + 1 + 2 + 3 · ~4-5 weeks · 2 engineers**

| Promise | Phase |
|:---|:---|
| Scan once, query forever | P1 (SQLite) + P2 (sync) |
| Token-efficient | P1 (DB-backed queries) |
| FP-resistant | P3 (VerifierPanel, `ci: fast_only`) |
| Graph survives scoped scans | P0 (G1 fix) + P1 (DB decoupled) |

**MVP acceptance criteria:**
1. `warden graph build` on warden-core produces graph with >90% symbol coverage
2. `warden scan --diff` on a 3-file change does NOT reduce graph symbol count
3. `warden_query_symbol who_uses <fqn>` returns results in <100ms
4. VerifierPanel F1 ≥ single-judge F1 on `verify/corpus/` AND FP rate strictly lower
5. CI PR check with `ci: fast_only` runs verification (was disabled before)

**What MVP does NOT include:** multi-language extractors (P4), LLM intent summaries (P5), token-context MCP tools (P6), CI cache automation (partially — basic cache in P2, full main-branch workflow in P2).

---

## 6. Gap-to-Phase Mapping

| Gap | Phase | Status |
|:---|:---|:---|
| G1 — Scoped scans clobber project graph | P0 (guard), P1 (DB architecture) | Fixed twice |
| G2 — Symbol graph is Python-only | P1 (Python on SQLite), P4 (JS/TS/Go/Java) | Split |
| G3 — No incremental graph maintenance | P2 | Primary fix |
| G4 — Graph queries don't scale, persistence is JSON | P1 | Primary fix |
| G5 — CALLS edges name-resolved, not semantically resolved | P4 (resolution pass + LSP) | Addressed |
| G6 — Single judge, off in CI | P3 | Primary fix |
| G7 — Release/distribution hygiene | P0 | Addressed |
| G8 — Memory/brain features thin | Out of scope | Deferred |
| G9 — GraphQueryService serves only 3 finding types | P3 (extend to all types) | Addressed |

---

## 7. Risk Register

| Risk | Phase | Mitigation |
|:---|:---|:---|
| G1 guard edge cases (symlinks, monorepo subpackages) | P0 | Test matrix: self-scan, monorepo sample, single-file scan |
| `CodeGraphBuilder` refactor breaks Python graph quality | P1 | `corpus eval verify/corpus/ --fast` before and after; keep `CodeGraph` domain model |
| Schema churn forces migration | P1 | ABC insulates consumers; v1 schema designed with intent columns nullable |
| VerifierPanel over-suppresses TPs | P3 | Corpus A/B gate blocks default-enable; tiebreaker fail-safe keeps CRITICAL/HIGH visible |
| JS/TS tree-sitter edge cases | P4 | Extract top-80% constructs first; known gaps in gap report; LSP confirmation as follow-up |
| Layer B LLM produces malformed JSON | P5 | Strict schema validation; retry 2× with jitter; fallback to Layer A + docstring |
| CI cache miss (cold start) | P2 | Main-branch workflow populates continuously; `restore-keys` fallback; sync self-heals from any base |
| SQLite WAL concurrent access | P1 | WAL supports concurrent readers; single writer with immediate timeout |

---

## 8. Effort Summary

| Phase | Effort | Cumulative (weeks) |
|:---|:---|:---|
| P0 — Stop the bleeding | 3 days | 0.5 |
| P1 — GraphStore on SQLite | 1.5 weeks | 2 |
| P2 — Incremental sync + CI | 1 week | 3 |
| P3 — VerifierPanel | 2 weeks | 5 (parallel with P4) |
| P4 — Multi-language extractors | 2-3 weeks | 5 (parallel with P3) |
| P5 — Intent Layer B | 1-1.5 weeks | 6.5 |
| P6 — Tools + routes + polish | 1.5 weeks | 8 |

**MVP (P0-P3):** 4-5 weeks, 2 engineers.
**Full (P0-P6):** 8-9 weeks, 2 engineers.
**With buffer:** 5-6 weeks MVP, 9-10 weeks full.

---

## 9. Points of Genuine Agreement (Not Compromise)

All three roadmaps independently converged on these — no concession needed:

- SQLite over KuzuDB (all three, independently, with same rationale)
- Layer A deterministic = MVP, Layer B LLM = later (all three)
- CI `cached_only` PRs / `fast_only` main (all three)
- G1 fix must be Phase 0 (all three)
- GraphStore ABC insulates from backend swaps (all three)
- `warden graph build` decoupled from scan scope (all three)

## 10. Unresolved: None

All material differences have been resolved. The remaining divergence is cosmetic (file naming conventions for new modules, exact column names in schema). Those are implementation details, not roadmap decisions.
