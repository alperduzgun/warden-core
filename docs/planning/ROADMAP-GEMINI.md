# Warden-Core Implementation Roadmap (v3.0)

**Status:** Implementation-Ready · **Reconciled from:** `WCORE-SOLUTIONS.md` & `WCORE-CODEGRAPH-INTENT.md`

This roadmap transforms Warden from a fragile, scan-time tool into a durable, project-wide intelligence platform. It prioritizes **Integrity** (don't clobber the graph), **Speed** (incremental sync & CI caching), and **Precision** (multi-agent verification).

---

## 1. The Hard Calls: Positions & Justifications

### I. The Store: SQLite (Standard) over KuzuDB (Optional)
*   **Position:** SQLite is the **default and only** mandatory backend. KuzuDB remains a speculative plugin (`pip install .[graph-kuzu]`).
*   **Justification:** WCORE’s queries are shallow (1-10 hops). SQLite recursive CTEs handle this with zero new binary dependencies and stdlib stability. Given KuzuDB’s recent archival/fork churn, SQLite is the only defensible choice for an Apache-2.0 tool that promises offline-first stability.

### II. The Intent Layer: Layer A (Deterministic) is the MVP
*   **Position:** Ship Layer A (Role Detection) immediately; defer Layer B (LLM Summaries) to the final phase.
*   **Justification:** 80% of intent value (e.g., "Is this a test seeder or a route handler?") can be derived deterministically from AST decorators and naming conventions. This provides immediate high-signal evidence to the VerifierPanel at zero token cost.

### III. The CI Strategy: `cached_only` PRs / `fast_only` Main
*   **Position:** PR checks **must never** call a smart-tier LLM for indexing or verification. They sync from a cached base graph and run fast-tier (local) verification only.
*   **Justification:** PRs must be fast (<2 min) and secure (no secrets needed). Main-branch builds (nightly/merge) act as the "indexing factory" where secrets are available to keep the graph and intent fresh.

### IV. VerifierPanel Placement: In-Pipeline Phase 3.5
*   **Position:** It replaces the single-judge `FindingVerificationService` entirely within the existing scan lifecycle.
*   **Justification:** A single LLM pass is the root cause of noise. The panel must land before the "Fortification" phase to ensure only verified findings are fixed, preventing the "hallucination-fixing-hallucination" loop.

---

## 2. Sequencing Rationale

1.  **Integrity First (Phase 0-1):** Fix the "clobbering" bug (G1) and move to a real database. We cannot build intelligence on a JSON foundation that wipes itself every scan.
2.  **Infrastructure Second (Phase 2):** Incremental sync and CI caching ensure the tool doesn't become a "slow gate" that developers disable.
3.  **Intelligence Third (Phase 3-4):** Once the graph is stable and fast, we expand it to other languages and add the multi-agent "noise-killer" panel.
4.  **Refinement Last (Phase 5):** Intent Layer B (LLM) is the optimization for agent efficiency, not the core guardian.

---

## 3. Phased Implementation Path

### Phase 0: Stop the Bleeding (Integrity & Hygiene)
*   **Goal:** Restore trust in the existing intelligence layer.
*   **Deliverables:** 
    *   Guard `IntelligenceSaver` writes (G1): Skip/merge when scan scope < project.
    *   Align `pyproject.toml` ↔ `CHANGELOG.md` ↔ `CLAUDE.md`.
    *   Publish Action to Marketplace (Issue #506).
*   **Gaps Closed:** G1 (Clobbering), G7 (Distribution).
*   **Effort:** 3 days (Risk: Low).

### Phase 1: Foundations (SQLite GraphStore & FTS)
*   **Goal:** Moving from memory-bound JSON to an indexed, persistent store.
*   **Deliverables:**
    *   `GraphStore` interface + SQLite implementation.
    *   Schema: `files`, `symbols`, `edges` with recursive CTE support.
    *   `graph_fts` table: FTS5 virtual table for symbol search.
    *   `warden graph build` command.
*   **Gaps Closed:** G4 (Scale), G8 (Fact Graph).
*   **Effort:** 1.5 weeks (Risk: Low).

### Phase 2: The Fast Loop (Incremental Sync & CI)
*   **Goal:** Zero-waste environment portability.
*   **Deliverables:**
    *   `graph_meta` tracking for `git_head` reconciliation.
    *   `warden graph sync`: Hash-based delta updater via `git diff`.
    *   `action.yml`: `actions/cache` integration (keyed by base SHA).
*   **Gaps Closed:** G3 (Incremental maintenance), CI Portability.
*   **Effort:** 1 week (Risk: Medium - Git merge-base complexity).

### Phase 3: Structural Depth (Multi-Language)
*   **Goal:** Deliver on the "Language Tier" promises.
*   **Deliverables:**
    *   Tier-1 Extractors: JS/TS symbols and outgoing edges.
    *   Tier-2 Extractors: Go, Java.
    *   LSP Edge Confirmer: Async task to flip `lsp_confirmed=1` on CALLS edges.
*   **Gaps Closed:** G2 (Python-only), G5 (Semantic resolution).
*   **Effort:** 3 weeks (Risk: Medium).

### Phase 4: The VerifierPanel (FP-Killer)
*   **Goal:** Near-zero noise via independent agreement.
*   **Deliverables:**
    *   `verifier_panel.py`: Implement Jerico-pattern (V1 Exploitability, V2 Reachability, V3 Intent).
    *   Agreement Engine: Majority-rule voting with smart-tier tiebreaker.
    *   `fast_only` CI mode: Enable verification in Actions using local models.
*   **Gaps Closed:** G6 (Single judge), G9 (Evidence types).
*   **Effort:** 2 weeks (Risk: High - Prompt robustness on local models).

### Phase 5: The Intent Engine (Agent Efficiency)
*   **Goal:** Answer "Why" and "What for".
*   **Deliverables:**
    *   `symbol_intent` Table: Layer A (Deterministic roles) + Layer B (Budgeted LLM summaries).
    *   `change_intent` Table: Layer C (Commit/PR intent) mapping hunks to symbols.
    *   `warden_task_context` enriched MCP tool.
*   **Gaps Closed:** G8 (Knowledge Graph).
*   **Effort:** 2 weeks (Risk: Low).

---

## 4. Verification & Acceptance
*   **Performance:** `warden graph sync` adds ≤10s to PR checks on cache-hit.
*   **Economics:** 90% reduction in agent token costs for architecture tasks (measured via `warden corpus eval --graph`).
*   **Precision:** VerifierPanel achieves F1 score ≥ 0.98 on `verify/corpus/`.
