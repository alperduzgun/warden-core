# Warden-Core Converged Roadmap

**Date:** 2026-06-11 · **Clashed from:** `ROADMAP-KIMI.md` + `ROADMAP-OPENCODE.md` + `ROADMAP-GEMINI.md`
**Target:** small team (2–3 engineers) · **MVP:** 5–6 weeks · **Full:** 10–12 weeks

---

## 1. Consensus Core (Locked — No Re-Litigation)

The three roadmaps independently arrived at identical architectural positions. These are locked:

| Decision | Consensus Position |
|---|---|
| **Storage backend** | SQLite (`sqlite3` stdlib, WAL mode) is the sole default `GraphStore`. KuzuDB/fork is a speculative `[graph-kuzu]` extra, gated on stable governance. Validated by codegraph (46.7k★) and by the archival of both KuzuDB (Oct 2025) and stack-graphs (Sept 2025). |
| **Intent Layer A vs B** | Layer A (deterministic role classifier: path patterns + AST decorators + naming conventions + centrality) is MVP and ships with the graph build. Layer B (LLM symbol summaries) is deferred until the graph is stable and incrementally maintained. |
| **CI token policy** | PR checks: `cached_only` / `fast_only` — zero smart-tier LLM calls. Layer A roles computed (free), Layer B summaries read from cached DB. Main/nightly builds: `fast_only` — fast-tier LLM may refresh intent, cache saved under merge SHA. Mirrors existing baseline-autopilot pattern. |
| **VerifierPanel placement** | Replaces `_verify_one` inside Verification phase (3.5). Upstream filters (heuristic, cache, high-precision exemptions) untouched. `ci: fast_only` runs V1+V2 in CI; V3 degrades gracefully when `symbol_intent` is absent. |
| **G1 priority** | P0, non-negotiable. Scoped scans must never clobber the project-wide graph. Every other phase is meaningless while G1 is live. |

---

## 2. Difference Resolution — Where Each Roadmap Won or Lost

### 2.1 Layer A timing — OPENCODE wins; KIMI/GEMINI concede

**Difference:** OPENCODE shipped Layer A with P1 (GraphStore). KIMI and GEMINI deferred it to the Intent phase (P5/P6).

**Resolution:** Layer A ships in **P1**.

**Why OPENCODE is right:** Layer A is zero-cost deterministic logic (path patterns, decorators, naming conventions, fan-in SQL aggregate) that runs during the build pass. There is no engineering reason to defer it. Shipping it in P1 means the VerifierPanel's V3 intent verifier has real `role` / `tags` data from day one, even before Layer B exists. Deferring it wastes 4–6 weeks of potential panel signal.

**Concession:** KIMI and GEMINI incorrectly treated "intent" as a monolithic phase. The 3-layer model (A/B/C) has *different* lifecycles; Layer A belongs with the build, Layer B with enrichment, Layer C with sync.

---

### 2.2 Layer C (change-intent) timing — OPENCODE wins; KIMI/GEMINI concede

**Difference:** OPENCODE shipped Layer C with P2 (Incremental Sync). KIMI and GEMINI bundled it with the Intent phase.

**Resolution:** Layer C ships in **P2**.

**Why OPENCODE is right:** Layer C is pure git parsing (conventional-commit parse + diff→symbol line-range intersection). It costs zero LLM tokens, produces append-only rows, and naturally belongs in the sync algorithm that already computes git diffs. There is no benefit to separating it.

---

### 2.3 CI portability timing — KIMI/GEMINI win; OPENCODE concedes

**Difference:** KIMI and GEMINI bundled CI caching into P2 (Sync). OPENCODE made it a separate P7 at the end.

**Resolution:** CI cache integration (`actions/cache` restore, main-branch graph workflow, `graph.intent` policy knobs) ships in **P2**.

**Why KIMI/GEMINI are right:** The sync algorithm's entire purpose is to make CI fast. If CI portability is a separate final phase, the graph doesn't benefit CI until week 10+. The cache key design, `restore-keys` prefix fallback, and `graph_meta.git_head` self-heal anchor are inseparable from the sync spec. OPENCODE's P7 would have left CI rebuilds happening for 7 extra weeks.

**Concession:** OPENCODE correctly identified all CI mechanics but sequenced them as an afterthought rather than a co-deliverable of sync.

---

### 2.4 VerifierPanel vs Multi-language ordering — KIMI wins; GEMINI/OPENCODE concede

**Difference:** KIMI put VerifierPanel before multi-language extractors. GEMINI and OPENCODE put multi-language first.

**Resolution:** Build order is **VerifierPanel → Multi-language**. However, multi-language extractors can be developed **in parallel** once P1 schema is stable.

**Why KIMI is right:** The core promise is "scan once, query forever, **FP-resistant**." A Python-only graph with a working VerifierPanel delivers more user value than a multi-language graph that floods CI with unverified false positives. FP resistance is architecture; language coverage is expansion. The VerifierPanel's V1 (exploitability, taint-based) and V3 (intent, Layer-A-based) do not require JS/TS symbols. V2 (reachability) works fine on Python call graphs.

**Concession:** GEMINI/OPENCODE treated multi-language as a prerequisite for "structural depth." Structural depth for the project's *primary* language (Python) is sufficient for MVP.

---

### 2.5 Token-context tools timing — blended position; all three partially concede

**Difference:**
- GEMINI bundled tools into the Intent phase.
- OPENCODE shipped basic tools (P5) before intent enrichment (P6).
- KIMI shipped tools last (P6) as a capstone.

**Resolution:** Basic graph query tools ship **with P1/P2** as part of the GraphStore query surface. Intent-enriched tools ship with P5.

**Why:** The existing MCP adapter (`audit_adapter.py`) already implements `warden_query_symbol`, `warden_graph_search`, etc. Porting these to read from SQLite instead of JSON is part of the GraphStore migration — not a separate phase. New tools (`warden_impact`, `warden_slice`) are thin SQL wrappers and should ship as soon as the recursive CTE queries exist (P1). Deferring them means agents cannot query the graph for 6+ weeks.

**Concession:** KIMI's "capstone" framing was too conservative. OPENCODE's separation was directionally correct but should be tighter.

---

### 2.6 MVP cut line — KIMI wins; OPENCODE partially concedes

**Difference:**
- KIMI: MVP = P0+P1+P2+P3 (full VerifierPanel, ~3–4 weeks, too optimistic).
- OPENCODE: MVP = P0+P1+P2+P4-partial (V1+V2 only, no V3, ~6 weeks).
- GEMINI: no explicit MVP subset.

**Resolution:** MVP = **P0 + P1 + P2 + P3** (full VerifierPanel with all 3 angles). Timeline: **5–6 weeks with 2 engineers**.

**Why:** The full panel (V1+V2+V3) is required for the jerico agreement rule to function as designed (3 verifiers → majority/tiebreaker logic). V3 degrades gracefully to docstring + project purpose when `symbol_intent` is sparse. A 2-verifier panel (OPENCODE's partial MVP) would have a broken agreement model (1/1 always contested → constant tiebreaker). The full panel is ~10% more effort than a partial one; the extra week is worth it.

**Concession on timeline:** KIMI's 3–4 week MVP estimate was too aggressive for a 2-person team. P1 (GraphStore) is 1.5–2 weeks of careful interface design, schema migration support, and query porting. OPENCODE's 6-week estimate is realistic but slightly conservative. The converged figure is **5–6 weeks**.

---

### 2.7 Effort estimates — calibrated to 10–12 weeks full, 5–6 weeks MVP

**Difference:**
- KIMI: 6–7 weeks full / 3–4 weeks MVP (overly optimistic).
- OPENCODE: 12 weeks full / 6 weeks MVP (realistic but conservative).
- GEMINI: ~10 weeks full (no explicit MVP).

**Resolution:** **5–6 weeks MVP, 10–12 weeks full build** with 2–3 engineers.

**Calibration rationale:**
- P1 (GraphStore) is the highest-risk phase. It requires ABC interface design, SQLite implementation, WAL concurrency testing, and MCP adapter porting. 1.5–2 weeks is correct; KIMI's implicit assumption that this could be compressed was wrong.
- VerifierPanel (P3) needs corpus A/B gating (`--panel`), prompt robustness testing, and agreement-rule edge cases. 2 weeks is right.
- Multi-language extractors (P4) are mechanical but tedious. 2–3 weeks for JS/TS + Go + Java is correct.
- Buffer week is non-negotiable for integration testing.

**Concession:** KIMI underestimated P1 and P3 by ~30%. OPENCODE's 12-week figure is accurate but can be tightened to 10–12 by parallelizing P4 with P3.

---

## 3. Converged Phased Roadmap

### P0 — Stop the Bleeding (G1, G7)
**Effort:** 2–3 days · **Risk:** Low · **Standalone value:** YES

| Deliverable | Files/Modules | Gap |
|---|---|---|
| Scope guard: `PreAnalysisPhase` skips unconditional `save_code_graph()` when scan scope ≠ project root; emit warning | `pre_analysis_phase.py:583-588` | G1 |
| Merge fallback: `IntelligenceSaver.merge_code_graph()` loads existing JSON, merges scoped nodes/edges, writes back (short-lived until P1) | `intelligence_saver.py` | G1 |
| Version alignment: single source of truth across `pyproject.toml`, `CHANGELOG.md`, `_version.py` | `pyproject.toml:7`, `docs/CHANGELOG.md`, `src/warden/_version.py` | G7 |
| Action Marketplace: close issue #506 | `action.yml` | G7 |

**Dependencies:** None. Must be first.

---

### P1 — GraphStore Foundation + Layer A Intent (G1 permanent fix, G3, G4, G8 partial)
**Effort:** 1.5–2 weeks · **Risk:** Medium (interface must survive 5 more phases) · **Standalone value:** YES

| Deliverable | Files/Modules | Gap |
|---|---|---|
| `GraphStore` ABC: `upsert_file`, `upsert_symbols`, `upsert_edges`, `delete_file`, `query_callers`, `query_callees`, `query_impact` (recursive CTE), `search` (FTS5), `get_status`, `export_json` | `src/warden/analysis/domain/graph_store.py` | G3, G4 |
| `SqliteGraphStore`: schema v1 (files, symbols, edges, graph_meta, graph_fts), WAL mode, per-file transactions, indexes | `src/warden/infrastructure/sqlite_graph_store.py` | G3, G4 |
| Schema migration: `graph_meta.schema_version` + `warden graph migrate` | `sqlite_graph_store.py` | future-proofing |
| Port `CodeGraph` queries to SQL: `who_uses`, `dependency_chain`, `find_orphan_symbols` | `sqlite_graph_store.py` | G4 |
| `warden graph build` CLI: full project parse, dispatch to Python extractor | `src/warden/cli/commands/graph.py` | G3 |
| `warden graph status` CLI: head, symbol/edge counts, language breakdown, staleness | `src/warden/cli/commands/graph.py` | operational |
| MCP adapter reads from SQLite instead of JSON; remove 60s JSON timeout | `src/warden/mcp/adapters/audit_adapter.py` | G4 |
| JSON export becomes derived artifact for backward compat | `intelligence_saver.py` | G4 |
| **Layer A** — deterministic role classifier: path patterns, AST decorators, naming conventions, fan-in centrality; stored in `symbol_intent` table (Layer B columns NULL) | `src/warden/analysis/services/role_classifier.py` | G8 partial |
| FTS5 virtual table over `fqn, name, docstring_head` | `sqlite_graph_store.py` | codegraph borrow |
| ROUTE nodes: framework-aware route extraction (Flask/FastAPI decorators → `ROUTE` edges) | `code_graph_builder.py` extensions | codegraph borrow |
| Basic query tools: `warden_query_symbol`, `warden_impact` (reverse CTE), `warden_slice` (wraps `context_slicer`) | `audit_adapter.py` | promise §2 |

**Dependencies:** P0.

**Key design decision:** `CodeGraph` domain model stays as in-memory intermediate during build. `GraphStore` is persistence/query only. This insulates extractors from storage changes.

---

### P2 — Incremental Sync + CI Portability + Layer C (G3, CI parity)
**Effort:** 1 week · **Risk:** Low-Medium (git merge-base edge cases) · **Standalone value:** YES

| Deliverable | Files/Modules | Gap |
|---|---|---|
| `warden graph sync` CLI: `git diff <stored_head>..HEAD` + untracked/modified, hash-based delta, per-file transaction, dangling-edge re-resolution | `src/warden/cli/commands/graph.py`, `sqlite_graph_store.py` | G3 |
| Connect-time hash reconciliation on MCP server start | `src/warden/mcp/server.py` | staleness insurance |
| Hook integration: pre-scan sync for `--diff`, pre-commit hook trigger | `src/warden/cli/commands/scan.py`, `.pre-commit-config.yaml` | G3 |
| `graph_meta.git_head` tracking | `sqlite_graph_store.py` | CI anchor |
| **Layer C** — change intent (deterministic): diff→symbol mapping + conventional-commit parse → `change_intent` rows | `src/warden/analysis/services/change_intent_tracker.py` | intent |
| **CI cache:** `actions/cache` restore in `action.yml` (key: `schema+OS+base_sha`) | `action.yml` | CI portability |
| **CI build-or-sync:** `warden graph sync --base` or fallback build | `action.yml` | CI portability |
| **Main-branch workflow:** `push: main` / nightly runs `warden graph build` + saves cache | `.github/workflows/warden-graph.yml` | CI portability |
| **Policy knobs:** `graph.intent.local: hybrid`, `graph.intent.pr_ci: cached_only`, `graph.intent.main_ci: fast_only` | `src/warden/config/` | CI policy |
| `--diff` + sync unification: one git diff feeds scan + sync + change_intent | `src/warden/cli/commands/scan.py` | efficiency |

**Dependencies:** P1.

---

### P3 — VerifierPanel (G6, G9)
**Effort:** 2 weeks · **Risk:** Medium-High (prompt robustness, agreement heuristics) · **Standalone value:** YES

| Deliverable | Files/Modules | Gap |
|---|---|---|
| `VerifierPanel` class: 3 independent verifiers, agreement rule, tiebreaker | `src/warden/analysis/services/verifier_panel.py` | G6 |
| V1 Exploitability: `context_slicer` slice + taint path, "is this actually dangerous?" | `verifier_panel.py` | G6 |
| V2 Reachability: graph evidence (callers, test-only flag, entry-point), extended `GraphQueryService` | `verifier_panel.py`, `graph_query_service.py` | G6, G9 |
| V3 Intent: `symbol_intent` role/tags + project purpose + docstring; degrades gracefully | `verifier_panel.py` | G6 |
| Agreement rule: 3/3 unanimous, 2/1 majority (≥0.70 mean conf), contested → tiebreaker (smart-tier, cap 0.85) | `verifier_panel.py` | G6 |
| Fail-safe by severity: CRITICAL/HIGH contested → pass through with `panel_status: contested` (fixes 0.5-fallback hole) | `verifier_panel.py` | G6 |
| `ci: fast_only` mode: V1+V2 on fast tier in CI, V3 skipped | `verifier_panel.py`, config | G6 |
| `GraphQueryService` extended from 3 to all structural/security finding types | `graph_query_service.py:23-29` | G9 |
| Panel verdict cache: `(finding_fingerprint, code_hash)` in existing verification cache | `verifier_panel.py` | cost control |
| Config: `verification.panel.enabled`, `verifiers`, `agreement`, `ci`, `max_panel_findings` | `.warden/config.yaml` | operability |
| Corpus A/B gate: `warden corpus eval --panel` | `src/warden/cli/commands/corpus.py` | quality gate |
| SARIF metadata: `properties.warden:panelVotes` | `src/warden/reports/` | trust signal |
| Unanimous-FP auto-append to corpus (feeds `--auto-improve`) | `verifier_panel.py` | self-improvement |
| MCP tool: `warden_verify_finding` | `src/warden/mcp/` | agent integration |

**Dependencies:** None from graph phases. Enhanced by P1 (graph for V2) and P4 (multi-language for richer V2), but not blocked. Can be developed in parallel with P1 once P0 is done.

**Acceptance gate:** `panel_f1 >= single_judge_f1` AND `panel_fp_rate < single_judge_fp_rate` on `verify/corpus/`. If not met, default to single-judge with extended evidence.

---

### P4 — Multi-Language Extractors (G2, G5)
**Effort:** 2–3 weeks · **Risk:** Medium (tree-sitter grammar edge cases) · **Standalone value:** YES (per language)

| Deliverable | Files/Modules | Gap |
|---|---|---|
| `LanguageExtractor` ABC | `src/warden/analysis/services/extractors/base.py` | G2 |
| JS/TS extractor: functions, classes, calls, imports, exports, arrow functions | `src/warden/analysis/services/extractors/javascript.py` | G2 (Tier-1) |
| Go extractor: funcs, structs, interfaces, calls, imports | `src/warden/analysis/services/extractors/go.py` | G2 |
| Java extractor: classes, methods, invocations, imports, extends/implements | `src/warden/analysis/services/extractors/java.py` | G2 |
| Refactor `CodeGraphBuilder` to dispatch to per-language extractors | `src/warden/analysis/services/code_graph_builder.py` | G2 |
| Resolution pass: within-file FQN, cross-file via imports, unresolved → `target_fqn_hint` + `target_id=NULL` | `sqlite_graph_store.py` | G5 |
| LSP confirmation: `ChainValidation` flips `lsp_confirmed` on CALLS edges | `src/warden/lsp/audit_service.py` | G5 |

**Dependencies:** P1. Can parallel with P3 after P1 schema is stable.

---

### P5 — Intent Enrichment (Layer B) + Enriched Tools (G8 partial)
**Effort:** 1.5–2 weeks · **Risk:** Low-Medium (LLM JSON schema validation) · **Standalone value:** YES

| Deliverable | Files/Modules | Gap |
|---|---|---|
| Layer B LLM pass: eligible symbols (≥5 LOC, non-test, centrality-ranked, capped by `max_llm_symbols`), fast-tier only | `src/warden/analysis/services/intent_enricher.py` | G8 |
| Input: `context_slicer` slice + Layer A role + project purpose → Output: `{intent, responsibility_tags, confidence}` | `intent_enricher.py` | G8 |
| Cache key: `(fqn, body_hash)`; recompute only on body change | `sqlite_graph_store.py` | cost control |
| `warden graph enrich` CLI / `--with-intent` flag on build | `src/warden/cli/commands/graph.py` | operability |
| `warden_intent` MCP tool: role, summary, tags, top symbols | `audit_adapter.py` | intent |
| `warden_change_history` MCP tool: last N `change_intent` rows | `audit_adapter.py` | intent |
| `warden_shared_intent` MCP tool: FTS5 search over `intent_summary` + `tags` | `audit_adapter.py` | intent |
| `warden_task_context` enriched with roles/one-liners | `audit_adapter.py` | intent |
| CI: `main_ci: fast_only` runs Layer B on changed symbols during main-branch build | `action.yml`, config | CI policy |

**Dependencies:** P1 (GraphStore + Layer A), P2 (incremental sync for body_hash invalidation).

---

### P6 — Polish + Optional Kuzu Scaffolding
**Effort:** 1 week · **Risk:** Low · **Standalone value:** YES

| Deliverable | Files/Modules | Gap |
|---|---|---|
| `audit-context --format markdown` fed from SQLite | `intelligence_saver.py` | operability |
| `warden graph export --dot/--json` for visualization | `src/warden/cli/commands/graph.py` | debugging |
| Kuzu backend stub: `KuzuGraphStore` implementing `GraphStore` ABC | `src/warden/infrastructure/kuzu_graph_store.py` | future option |
| `[graph-kuzu]` optional dependency group in `pyproject.toml` | `pyproject.toml` | future option |
| Graph benchmark suite: token/tool-call deltas on real question sets | `tests/benchmark/` | quality gate |

**Dependencies:** P1–P5.

---

## 4. Sequencing, Parallelization & Dependency Graph

```
P0 (Stop bleeding)
  │
  ▼
P1 (GraphStore + Layer A) ─────────────┬────────────────┐
  │                                    │                │
  ▼                                    ▼                ▼
P2 (Sync + CI + Layer C)             P3 (VerifierPanel) P4 (Multi-lang)
  │                                (parallel w/ P1 after P0)
  │                                    │                │
  └────────────┬───────────────────────┘                │
               │                                        │
               ▼                                        ▼
             P5 (Intent B + enriched tools) ◄───────────┘
               │
               ▼
             P6 (Polish + Kuzu stub)
```

**Critical path:** P0 → P1 → P2 → P5 → P6 (10–12 weeks with 2 engineers, accounting for parallel work).

**Parallel tracks:**
- **P3 (VerifierPanel)** starts immediately after P0. It uses existing taint paths and file-level signals; it does not need the SQLite graph to be complete. V2 gets sharper when P1/P4 land, but the panel's core value (prompt diversity + agreement rule) is available from day one.
- **P4 (Multi-language)** starts once P1 schema is stable (end of P1 week 1). It writes new rows into the same tables; no schema changes required.

**What MUST come first:**
- P0 before everything (G1 is active damage).
- P1 before P2, P4, P5 (GraphStore is the storage primitive).
- P2 before P5 (incremental sync is the invalidation primitive for Layer B body_hash cache).

**What is deferrable post-MVP:**
- Go/Java extractors (JS/TS is the Tier-1 promise; Go/Java can ship as "beta").
- Layer B LLM pass (Layer A + docstrings give useful answers; Layer B is enrichment).
- Kuzu backend stub.
- Graph export/visualization.

---

## 5. MVP Cut Line

**MVP = P0 + P1 + P2 + P3.**

| Promise | MVP Delivery |
|---|---|
| **Scan once, query forever** | P1 (SQLite DB) + P2 (`graph sync` keeps it fresh) |
| **Token-efficient** | P1 (DB-backed queries replace file reads; `who_uses` in <100ms) |
| **FP-resistant** | P3 (VerifierPanel replaces single judge; `ci: fast_only` runs in CI) |
| **Project-wide graph survives scoped scans** | P0 (merge guard) + P1 (DB decoupled from scan scope) |

**MVP does NOT include:**
- Multi-language extractors beyond Python (P4)
- Layer B LLM intent summaries (P5)
- Full intent-enriched MCP tool suite (basic tools in P1, enriched in P5)
- Kuzu optional backend (P6)
- Graph visualization/export (P6)

**MVP timeline:** 5–6 weeks with 2 engineers.

**MVP acceptance criteria:**
1. `warden graph build` on warden-core produces >90% Python symbol coverage.
2. `warden scan --diff` on a 3-file change does NOT reduce total graph symbol count.
3. `warden_query_symbol who_uses <fqn>` returns in <100ms.
4. VerifierPanel `corpus eval --panel` shows F1 ≥ single-judge F1 AND FP rate strictly lower on `verify/corpus/`.
5. CI PR check with `ci: fast_only` runs verification (was entirely disabled before).
6. `warden graph sync` after a 1-file commit completes in <5s.

---

## 6. Effort Summary (Converged)

| Phase | Effort | Cumulative (weeks, 2 eng) | Notes |
|:---|:---|:---|:---|
| P0 — Stop the bleeding | 2–3 days | 0.5 | Sequential |
| P1 — GraphStore + Layer A | 1.5–2 weeks | 2.5 | Critical path |
| P2 — Sync + CI + Layer C | 1 week | 3.5 | Critical path |
| P3 — VerifierPanel | 2 weeks | 5.5 | Parallel w/ P1 after P0 |
| P4 — Multi-language | 2–3 weeks | 6 (parallel) | JS/TS first; Go/Java beta |
| P5 — Intent B + enriched tools | 1.5–2 weeks | 8 | After P2 |
| P6 — Polish + Kuzu stub | 1 week | 9 | Capstone |
| **Buffer / integration / bugfix** | 1–2 weeks | **10–12** | Non-negotiable |

**MVP (P0–P3):** 5–6 weeks, 2 engineers.
**Full (P0–P6 + buffer):** 10–12 weeks, 2–3 engineers.

---

## 7. Risk Register (Converged)

| Risk | Severity | Mitigation | Phase |
|:---|:---|:---|:---|
| G1 guard has edge cases (symlinks, monorepo subpackages) | Medium | Test matrix: self-scan, sample monorepo, single-file scan | P0 |
| `CodeGraphBuilder` refactor breaks Python graph quality | High | `warden corpus eval verify/corpus/ --fast` gate before/after | P1 |
| Schema churn forces migration before v1 stabilizes | Medium | ABC interface insulates consumers; v1 schema reserves nullable columns for P4/P5 additions | P1 |
| VerifierPanel over-suppresses real findings | Medium | `corpus eval --panel` A/B gate; start with `agreement: majority`; `max_panel_findings: 50` cap | P3 |
| JS/TS extractor grammar gaps (dynamic imports, re-exports) | Medium | Top-80% constructs first; document gaps; LSP confirmation as follow-up | P4 |
| SQLite WAL contention (MCP server + CLI + pre-commit) | Low | WAL mode supports concurrent readers; single writer with timeout | P1 |
| GitHub Actions cache eviction | Low | `graph.db` is ~tens of MB; `restore-keys` prefix fallback handles partial eviction | P2 |
| Layer B LLM produces malformed JSON | Low | `jsonschema` validation; retry 2× with temperature jitter; fallback to Layer A | P5 |

---

## 8. Gap-to-Phase Mapping (Converged)

| Gap | Phase | Status |
|:---|:---|:---|
| G1 — Scoped scans clobber project graph | P0 (guard) + P1 (DB architecture) | Fixed |
| G2 — Symbol graph is Python-only | P4 | Addressed |
| G3 — No incremental graph maintenance | P2 | Fixed |
| G4 — Graph queries don't scale, persistence is JSON | P1 | Fixed |
| G5 — CALLS edges name-resolved, not semantically resolved | P4 (resolution pass + LSP confirmation) | Mitigated (explicit unresolved markers) |
| G6 — Verification is single judge, off in CI | P3 | Fixed |
| G7 — Release/distribution hygiene | P0 | Addressed |
| G8 — Memory/brain features thin or optional | P1 (Layer A) + P2 (Layer C) + P5 (Layer B) | Addressed in phases |
| G9 — GraphQueryService serves only 3 finding types | P3 | Fixed |

---

## 9. Genuinely Unreconciled Points

**None.** All three roadmaps were architecturally aligned. The differences were tactical (bundling, sequencing, effort calibration) and all have been resolved above with explicit concessions. The converged plan is buildable, defensible, and ready for execution.
