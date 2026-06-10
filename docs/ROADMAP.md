# ROADMAP-FINAL — Ratified Plan (Technical Authority Review)

**Date:** 2026-06-11 · **Ratifies:** ROADMAP-CONVERGED-OPENCODE.md + ROADMAP-CONVERGED-KIMI.md (originals: GEMINI, OPENCODE, KIMI) · **Reviewed against:** WCORE-SOLUTIONS.md (G1–G9), WCORE-CODEGRAPH-INTENT.md, and the codebase itself.

**Verdict: RATIFIED WITH CORRECTIONS.** The converged architecture is sound and in several places *better* than my original phasing (concessions in §3). But the two convergences contradict each other on the VerifierPanel's dependencies, both under-state the CI LLM-availability problem, one stuffs Phase 1 too full, and both silently over-claim gap closure for G5/G7/G8. Corrections below; definitive plan in §5.

---

## 1. Fidelity Check — does the converged plan close G1–G9?

| Gap | Converged claim | Verdict |
|:---|:---|:---|
| **G1** graph clobber (`pre_analysis_phase.py:584-588`) | P0 guard + P1 DB | ✅ Faithful — with one correction: P0 should be **skip-guard only**, not merge (C3) |
| **G2** Python-only graph (`code_graph_builder.py:98-101`) | P1 Python-on-SQLite, P4 JS/TS/Go/Java | ✅ Faithful. JS/TS-first inside P4 is the right priority (Tier-1 promise) |
| **G3** no incremental maintenance | P2 sync | ✅ Faithful |
| **G4** O(E) queries + JSON persistence (`code_graph.py:113-122`) | P1 | ✅ Faithful |
| **G5** name-resolved CALLS (`code_graph_builder.py:360`) | P4 "Addressed" (OPENCODE-conv) / "Mitigated" (KIMI-conv) | ⚠️ **KIMI-conv wording is correct, OPENCODE-conv over-claims.** P4 makes ambiguity explicit (`target_id=NULL` + hint) and adds optional LSP confirmation; ambiguous same-name cross-file calls remain unresolved. G5 = *mitigated*, true resolution is post-roadmap (C5) |
| **G6** single judge, fail-open 0.5, off in CI (`finding_verifier.py:264-269`, `pipeline_phase_runner.py:172-180`) | P3 panel | ✅ Faithful in structure — but the CI mode spec has a real hole (C2), and both convergences dropped the severity-asymmetric UNCERTAIN rule (C6) |
| **G7** version drift, Marketplace, Rust wheels | P0 "Addressed" | ⚠️ **Partial.** Version + Marketplace yes; the Rust wheel matrix (silent slow fallback at `discoverer.py:141-147`) was in G7 and fell out of both convergences without being listed as deferred (C5) |
| **G8** memory/brain thin | OPENCODE-conv: "out of scope"; KIMI-conv: "addressed in phases" | ⚠️ **Both half-right.** Intent Layers A/B/C genuinely deliver the knowledge-graph slice of G8. Vector search and Hub catalog stay deferred. Status: *partial by design* (C5) |
| **G9** GraphQueryService 3 types only (`graph_query_service.py:23-29`) | P3 extension | ✅ Faithful |

**Mis-sequencing check:** P0-first is correct and truly unblocking — the guard is a precondition for trusting *any* graph the later phases build. The one sequencing claim that needed verification is "VerifierPanel at P3 with only Python graph + taint" — **verified true, and stronger than the convergences state**: during a scan, V1's taint evidence (`context.taint_paths`, populated in Pre-Analysis) and V2's graph evidence (`pipeline_context.code_graph`, the in-memory graph set at `pre_analysis_phase.py:580`) exist **today, without any SQLite work**. The panel's hard dependency is P0 only. What P1 actually adds to the panel is *project-wide* V2 evidence on scoped/`--diff` scans (callers outside the scan scope) — a quality upgrade, not an enabler. See C1.

---

## 2. Errors and Corrections

### C1 — The two convergences contradict each other on P3's dependencies; both are partly wrong

- OPENCODE-conv §4: *"P2 before P3 — panel's CI mode needs sync to work"*, P3 starts mid-P2.
- KIMI-conv P3: *"Dependencies: None from graph phases… can be developed in parallel with P1 once P0 is done."*

**Ruling: KIMI-conv is right about the start point, wrong to say "none"; OPENCODE-conv's P2-before-P3 is not a real dependency.** The panel replaces `_verify_one` inside the Verification phase and consumes scan-time context objects that exist now (taint paths, in-memory CodeGraph, `context_slicer`). CI cache (P2) makes CI panel runs *cheaper*, it does not enable them — `ci` mode is a config branch in the panel itself. Definitive sequencing: **P3 starts immediately after P0, parallel with P1**, with a scheduled "V2 evidence upgrade" checkpoint when P1's `GraphStore` lands (swap in project-wide caller queries). This also un-blocks the corpus A/B gate early — the riskiest validation in the whole plan gets maximum calendar time.

### C2 — "`ci: fast_only` runs V1+V2 in CI" silently assumes an LLM exists on the runner

All five documents repeat this. Reality on GitHub-hosted runners: **fast tier = Groq (needs a secret, absent on fork PRs) or Ollama (not installed; cold model pull is minutes; CPU-only inference is slow)** — and wcore's own code documents CPU-Ollama serialization by forcing `ExecutionStrategy.SEQUENTIAL` in CI (`pipeline_phase_runner.py:182-196`). Two LLM calls per finding on CPU Ollama can threaten the Action's `timeout 600` (`action.yml:133`) on finding-heavy scans.

**Correction — the CI ladder needs a third, bottom rung, and it must be the keyless default:**

```yaml
verification.panel.ci: deterministic   # DEFAULT for PR CI (fork-safe, key-free):
                                       #   no LLM. V2's evidence is computed deterministically
                                       #   (graph reachability, test-only flag, suppression/learned-
                                       #   pattern priors) and applied as a scoring gate; findings
                                       #   that fail it are flagged `unverified_low_evidence`, not dropped.
                       fast_only       # opt-in when the repo provides GROQ_API_KEY or a runner with Ollama:
                                       #   V1+V2 LLM verifiers, severity-ordered, max_panel_findings cap
                       full            # local / self-hosted: V1+V2+V3 + smart-tier tiebreaker
```

Tiebreaker availability follows the same ladder: in CI without smart tier, contested findings skip the tiebreaker and go straight to the severity fail-safe (CRITICAL/HIGH pass `panel_status: contested`, MEDIUM/LOW suppressed-as-noise). The MVP acceptance criterion is reworded accordingly: *"CI PR check runs the verification phase in `deterministic` mode with zero LLM calls (was: entirely disabled)"* — still a true fix of G6 (today CI sets `enable_issue_validation = False`, full stop), without promising LLM inference the runner can't deliver.

### C3 — Cut `merge_code_graph()` from P0

Both convergences spec a JSON merge fallback in P0. A correct merge (stale-node eviction for re-scanned files, rename handling, edge dedup) is real engineering against a storage format that **P1 deletes two weeks later**. KIMI-conv even calls it "short-lived until P1" — then don't build it. **P0 = skip-guard + warning only** (scoped scan ⇒ never write `.warden/intelligence/`; the graph goes *stale* instead of *wrong*, and `warden refresh`/full scan rebuilds it). This shrinks P0 to 1–2 engineering days. The Marketplace listing (#506) stays in P0 but is flagged **admin-gated external work** (KIMI original's risk register had this right) — it must not block the P1 start.

### C4 — ROUTE nodes out of P1

KIMI-conv added framework-aware ROUTE extraction to P1 (its line 150); OPENCODE-conv has it in P6. P1 is already the critical-path phase carrying the highest-risk refactor (CodeGraphBuilder → GraphStore). Routes are a precision upgrade, not MVP, and the JS half of the route story needs P4's extractor anyway. **Ruling: routes go to P6 (OPENCODE-conv position).** Keep P1 lean: store, schema, queries, build CLI, MCP port, Layer A.

### C5 — Honest gap-status bookkeeping

The final gap table (§6) records: **G5 = mitigated** (explicit unresolved markers + optional LSP; not solved), **G7 = partial** (Rust wheel matrix explicitly deferred to post-roadmap packaging work — it silently vanished from both convergences), **G8 = partial by design** (intent layers in; vector search + Hub catalog out). Over-claiming closure is how the next "gap analysis" report gets written about *this* plan.

### C6 — Restore the dropped agreement-rule details

Both convergences compressed my §4 agreement spec and lost two load-bearing details:

1. **UNCERTAIN severity asymmetry** (WCORE-SOLUTIONS §4.2): UNCERTAIN counts as a half-vote toward FP for severity < HIGH and toward TP for severity ≥ HIGH. Without it, UNCERTAIN-heavy panels on critical findings drift toward suppression — the exact fail-open-in-reverse we're fixing.
2. **"2/1 with mean conf ≥ 0.70"** must mean the **majority side's** mean confidence, not all three (a confident dissenter would otherwise drag a solid 2-vote majority into tiebreak).

Also confirmed against code while ratifying: the current fallback path sets `is_true_positive: True` at confidence 0.5 with only a `fallback: True` metadata flag (`finding_verifier.py:264-269`) — fail-open, exactly as G6 claimed. The panel's severity fail-safe is the fix; no extra P0 patch needed (the flag exists, it's just never surfaced — P3's SARIF `panel_status` covers it).

### C7 — Timeline: ratify KIMI-conv's 5–6 weeks MVP, not OPENCODE-conv's 4–5

OPENCODE-conv's 4–5 weeks assumes P3 overlaps near-perfectly and integration is free. With 2 engineers: P0 (0.5w) → P1 (2w, critical path) ∥ P3 (2w, starts after P0 per C1) → P2 (1w) → corpus gating + integration buffer (1w). **MVP 5 weeks nominal, 6 with buffer. Full plan: 9–11 weeks** (between the two convergences' 8–9 and 10–12; the spread is P4's 2–3w variance and the buffer).

### C8/C9 — Two small spec clarifications (recorded so they don't bite)

- **Build-pass internal order** for Layer A: extract symbols/edges → resolution pass → fan-in aggregate → role/centrality classify. Centrality needs edges; classify last.
- **PR-side `change_intent` rows are ephemeral by design**: a PR runner's DB (restored from base key) gains the PR's change-intent rows, but `actions/cache` only saves under the new key on miss — PR rows never pollute the main-branch cache. Main's own workflow writes the canonical history. One sentence of documentation in P2 prevents a confused bug report later.

---

## 3. Concessions — where the roadmaps improved on my reports

Stated plainly, because the convergence got these *right* and my reports had them wrong or weaker:

1. **Layer A into P1** (OPENCODE original; both convergences). My WCORE-CODEGRAPH-INTENT put all intent in a late phase. Wrong: Layer A is free, runs in the build pass, and gives V3 real `role`/`tags` data from week 2. The "intent is one phase" framing in my report was organizational, not technical.
2. **Layer C into P2** (OPENCODE original). Same git diff, same sync transaction, ~50 lines. My bundling would have re-computed the diff or stored state for nothing.
3. **CI portability merged into P2** (GEMINI/KIMI originals). My separate Phase 7 would have left CI rebuilding the graph for weeks after sync existed. The cache key and `git_head` self-heal are sync features, not a separate concern.
4. **VerifierPanel ahead of multi-language** (KIMI original). My ordering (languages P3, panel P4) treated them as equals; KIMI's value argument — a Python-only panel-guarded wcore beats a multi-language FP-flood — is correct, and C1 strengthens it further (panel needs even less than KIMI claimed).
5. **Basic query tools in P1, not a late tools phase** (KIMI-conv §2.5). Porting the MCP adapter to SQLite *is* shipping query tools; holding `warden_impact` (a recursive CTE wrapper) for a "tools phase" was my over-staging.
6. **Process hardening I didn't spec:** schema migration support from v1 (`graph_meta.schema_version` + versioned SQL), and the corpus-eval before/after gate on the CodeGraphBuilder refactor. Both are exactly right.

---

## 4. The MVP Cut — confirmed with one swap

**MVP = P0 + P1 + P2 + P3 is correct** and survives the smallest-plan test:

- Remove P2? → graph goes stale on every commit; "query forever" dies. No.
- Remove P3? → FP promise stays broken where users see findings (CI). No.
- Trim inside P1? → yes: routes out (C4). Everything else in P1 is load-bearing.
- Add anything? → no. Layer B, languages, route nodes, Kuzu stub all correctly post-MVP.

One acceptance-criteria correction (per C2): criterion 5 becomes *"CI PR check runs verification in `deterministic` panel mode with zero LLM calls; `fast_only` verified separately on a runner with Groq/Ollama configured."*

---

## 5. Definitive Roadmap

> Deliverable detail lives in the converged docs; this table is the binding sequence, scope, and gates. Where this table conflicts with either convergence, **this table wins** (corrections C1–C9 applied).

| Phase | Scope (deltas vs. convergences in **bold**) | Effort | Hard deps | Gate |
|:---|:---|:---|:---|:---|
| **P0 — Stop the bleeding** | Skip-guard on `IntelligenceSaver` writes for scoped scans (**no merge fallback — cut**, C3); warning log; version alignment (`pyproject.toml:7` ↔ CHANGELOG ↔ `_version.py`); Marketplace #506 (**admin-gated, non-blocking**, C3) | **1–2 days** eng + external admin | none | Scoped scan leaves `.warden/intelligence/` byte-identical; regression test in suite |
| **P1 — GraphStore on SQLite** | `GraphStore` ABC + `SqliteGraphStore` (WAL, schema v1: files/symbols/edges/graph_meta/graph_fts, indexes); migration scaffolding; query port (recursive CTE impact, FTS5 search); `warden graph build`/`status`; MCP adapter → DB; JSON export becomes derived artifact; Layer A role classifier (**build order: extract → resolve → fan-in → classify**, C8); basic tools `warden_impact`, `warden_slice` ship here; **ROUTE nodes removed → P6** (C4) | 1.5–2 wks | P0 | Build <60s on warden-core; `who_uses` <50ms; corpus eval F1 unchanged pre/post refactor; MCP reads DB |
| **P2 — Sync + CI portability + Layer C** | `warden graph sync` (git-diff delta, hash check, dangling-edge healing, `git_head`); MCP connect-time reconciliation; `--diff` pre-scan hook (one diff feeds scan+sync+intent); Layer C change-intent (deterministic only); `actions/cache` in `action.yml` + main-branch workflow (fetch-depth documented); `graph.intent` policy knobs; **PR-side change_intent ephemerality documented** (C9) | 1 wk | P1 | 1-file sync <5s; CI cache-hit adds <10s; PR run = zero LLM calls |
| **P3 — VerifierPanel** | Panel + 3 angles + agreement rule (**majority-side mean ≥0.70; UNCERTAIN severity asymmetry restored**, C6); severity fail-safe replaces the fail-open 0.5 path (`finding_verifier.py:264-269`); **CI ladder `deterministic`/`fast_only`/`full`, default `deterministic`** (C2); tiebreaker-absent handling in CI (C2); `GraphQueryService` → all finding types (G9); verdict cache; corpus A/B gate `--panel`; SARIF `panelVotes`; unanimous-FP → corpus → `--auto-improve`; `warden_verify_finding` MCP | 2 wks | **P0 only** (C1); V2-upgrade checkpoint when P1 lands | Panel F1 ≥ single-judge AND FP rate strictly lower on `verify/corpus/`; CI `deterministic` mode runs keyless without crash |
| — **MVP line** — | **P0–P3 · 5–6 weeks · 2 engineers** (C7) | | | five criteria of §4 |
| **P4 — Multi-language extractors** | `LanguageExtractor` ABC; Python refactor; JS/TS first, Go/Java beta; resolution pass; LSP `lsp_confirmed` write-back. **G5 status: mitigated, not fixed** (C5) | 2–3 wks | P1 (parallel w/ P3 tail) | Non-empty graphs for sample Express/Go/Java apps |
| **P5 — Intent Layer B + enriched tools** | Budgeted fast-tier LLM pass (eligibility, centrality order, `(fqn, body_hash)` cache, `max_llm_symbols`); `warden graph enrich`/`--with-intent`; `warden_intent`, `warden_change_history`, `warden_shared_intent`; `warden_task_context` enrichment; `main_ci: fast_only` wiring | 1.5–2 wks | P1, P2 | Intent queries ≤200 tokens, zero file reads; PR CI still zero-LLM |
| **P6 — Polish** | **ROUTE nodes land here** (C4: Python + JS frameworks, post-P4); `audit-context` markdown from DB; `graph export --dot/--json`; Kuzu stub + `[graph-kuzu]` extra; codegraph-style token benchmark (`corpus eval --graph`) | 1–1.5 wks | P1–P5 | Benchmark shows ≥90% token reduction on the standard question set |

**Full plan: 9–11 weeks, 2 engineers** (C7). Parallelization: Engineer A = P0→P1→P2→P5→P6; Engineer B = P3 (from day 3)→P4→P6.

**Post-roadmap (explicitly deferred, recorded so nothing "falls through the cracks" silently):** Rust wheel matrix (G7 remainder); true semantic call resolution (G5 remainder); vector search default-on + Hub catalog (G8 remainder); Kotlin/Dart/Swift/Ruby/PHP extractors; issue #522 (`--diff` rename mismatch); Kuzu-fork adoption decision.

---

## 6. Final Gap Status

| Gap | Phase(s) | Honest status at full plan |
|:---|:---|:---|
| G1 | P0 + P1 | **Fixed** |
| G2 | P1 + P4 | **Fixed** for Py/JS/TS; Go/Java beta |
| G3 | P2 | **Fixed** |
| G4 | P1 | **Fixed** |
| G5 | P4 | **Mitigated** (explicit unresolved + LSP confirm); full fix post-roadmap |
| G6 | P3 | **Fixed** (incl. fail-open 0.5 path; CI runs `deterministic` minimum) |
| G7 | P0 | **Partial** (version + Marketplace; Rust wheels deferred) |
| G8 | P1/P2/P5 | **Partial by design** (intent in; vector/Hub deferred) |
| G9 | P3 | **Fixed** |

---

## 7. Remaining Disputes for the User

Genuine open calls that ratification cannot settle unilaterally:

1. **CI panel default: `deterministic` vs `fast_only`.** I ruled `deterministic` as the keyless, fork-safe default (C2). If you are willing to require `GROQ_API_KEY` as a repo secret for wcore's own CI (and accept that fork PRs degrade), `fast_only` as default gives stronger CI FP-filtering on day one. This is a product posture choice — privacy/zero-config identity vs. CI verification strength.
2. **Team size assumption.** Both convergences price for 2 engineers (KIMI-conv allows 2–3). If this is actually a 1-person effort, the parallel tracks collapse and MVP realistically becomes ~8–9 weeks sequential — say so now rather than discovering it at week 5.
3. **Marketplace publish (#506)** is org-admin work outside engineering control. If it stalls, P0 is still "done" per this plan (the guard is the engineering deliverable); the README's `@v1` install promise stays broken until the admin task completes — flagging because G7 closure depends on it.

---

*Ratified by the author of WCORE-SOLUTIONS.md / WCORE-CODEGRAPH-INTENT.md after re-verification of the disputed code paths: `finding_verifier.py:264-269` (fail-open fallback confirmed), `pre_analysis_phase.py:580-588` (in-memory graph available to panel pre-P1; unconditional save confirmed), `pipeline_phase_runner.py:172-196` (CI disables verification; CPU-Ollama sequentialization confirmed), `action.yml:133` (600s timeout envelope).*
