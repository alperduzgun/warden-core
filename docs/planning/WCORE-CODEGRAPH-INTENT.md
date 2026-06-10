# WCORE Code-Graph Deepening: Intent Layer + Local↔CI Portability

**Date:** 2026-06-11 · **Follow-up to:** `WCORE-SOLUTIONS.md` (§3 GraphStore design, §3.5 incremental sync, §4 VerifierPanel) · **Scope:** read-only research & design

Goal unchanged: **scan once, query forever, near-zero tokens per query.** This report adds two dimensions the prior design didn't cover: (1) an **intent layer** on top of the structural graph — what code is *for* and *why it changed* — and (2) making the whole graph+intent stack run identically **locally and on ephemeral CI runners** (GitHub Actions).

---

## 1. codegraph and the Alternatives Landscape

### 1.1 colbymchenry/codegraph — primary reference

Source: [github.com/colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) (MIT, TypeScript, 46.7k★, v0.9.9 June 2026 — very active).

**What it is:** a "pre-indexed semantic code knowledge graph" for AI coding agents (Claude Code, Cursor, Codex). Its pitch is nearly verbatim our goal: *"Agents query the graph instantly instead of scanning files,"* with measured results of **~16% cheaper · ~58% fewer tool calls** on architecture questions across 7 benchmark repos.

**How it builds/stores:**

| Aspect | codegraph's choice | Comment vs. WCORE-SOLUTIONS §3 |
| :--- | :--- | :--- |
| Parser | tree-sitter, 20+ languages | Identical to our plan (wcore already vendors tree-sitter for 7) |
| Store | **SQLite** (`.codegraph/codegraph.db`), **WAL mode**, **FTS5** full-text | **Independently validates our §3.2 recommendation** — the most popular tool in this space chose exactly tree-sitter + SQLite, not a graph DB |
| Nodes/edges | functions/classes/methods/properties/**routes**; `calls/imports/extends/implements/references` | Superset of our §3.3; "routes" is framework-aware (14+ frameworks: Django, FastAPI, Express…) |
| Embeddings | None required; FTS5 does search | Matches our "RAG is complement, not substrate" verdict |
| Incremental | OS file-watcher (FSEvents/inotify), 2s debounce, hash reconciliation on connect | Watcher-daemon model; wcore is hook/scan-triggered instead (see §1.3) |
| Query surface | MCP: `codegraph_explore/search/callers/callees/impact/node/files/status`; CLI: `index/sync/query/callers/callees/impact/affected/serve --mcp` | Near-1:1 with our planned `warden_query_symbol`/`warden_impact`/`warden_task_context` |

**Applicable to warden-core?** Yes — as *concept validation*, not as code. It's a TS/Node codebase (bundles its own Node runtime); wcore is Python with its own AST cache, `CodeGraph` domain model, MCP server, and LSP layer already in place (`WCORE-SOLUTIONS.md` §3.1). Importing codegraph would duplicate all of that and add a foreign runtime.

**Adopt** (concepts):
1. **FTS5 virtual table** over symbol names/docs/intent — gives `warden_graph_search` real search semantics for free (we had only LIKE-style fuzzy matching planned).
2. **`explore`-style grouped output** — one tool call returns relevant symbols *with their source snippets grouped by file*; this collapses the agent's "search → read → read" loop into one round-trip. Maps onto our `warden_task_context` + `context_slicer`.
3. **Framework-aware route nodes** — `URL pattern → handler` edges. Wcore already detects frameworks (`gap_report.detected_framework`, taint model packs for Flask/FastAPI/Express); emitting `ROUTE` nodes makes "what handles POST /api/users" a 1-row query and sharpens taint-source mapping.
4. **Connect-time hash reconciliation** — on MCP server start, compare stored file hashes vs. disk and sync the delta. Cheap staleness insurance that complements git-diff sync (§3.5 prior report).
5. **Benchmark methodology** — measure token/tool-call deltas on real question sets; adopt for `warden corpus eval --graph` so the token claims in these reports become CI-verifiable numbers.

**Skip:** the bundled Node runtime and installer machinery; the always-on file-watcher daemon (wcore's trigger points — scan, pre-commit hook, MCP sync call — fit its pipeline identity better than a background process); MIT code reuse (different language, no need).

**What codegraph does NOT have: an intent layer.** Its graph is purely structural + framework-topological. Nothing answers "what is this module *for*" or "why did this change." That is wcore's differentiation opportunity (§2) — wcore already owns the ingredients (LLM tiers, ProjectPurposeDetector, triage, verification) that a structural indexer like codegraph lacks.

### 1.2 Alternatives survey

| Tool | Approach / storage | Intent or structure? | Local-runnable | CI-friendly | Verdict for wcore |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sourcegraph SCIP** ([scip repo](https://github.com/sourcegraph/scip)) | Protobuf index format + per-language indexers (scip-python, scip-typescript…); successor to LSIF | Structure + hover docs (docstrings travel with symbols); no intent | Yes (CLI indexers) | **Excellent** — "emit index file in CI, upload" is its native workflow | **Borrow two ideas:** (a) the *index-as-CI-artifact* lifecycle (§3 below), (b) its stable symbol-moniker grammar (`scheme manager pkg version descriptor`) as inspiration for stable FQNs across renames/versions. Don't adopt the format itself — protobuf indexes are write-once snapshots, not incrementally-updatable DBs |
| **GitHub stack-graphs** ([repo](https://github.com/github/stack-graphs)) | tree-sitter DSL for name binding; powered GitHub precise code-nav | Structure (name resolution) only | Yes (Rust lib) | Designed for zero-config per-file indexing | **Archived Sept 9, 2025** — same fate as KuzuDB (prior report). Its core insight — *per-file incremental indexes that don't need whole-program analysis* — is already embodied in our §3.5 file-granular invalidation. Validate the principle, skip the dependency |
| **Glean** (Meta, [glean.software](https://glean.software/)) | Fact database + Angle query language; per-language indexers | Structure + docs; "derived predicates" precompute views | Yes but heavy (server, Haskell) | Used in Meta-scale CI, overkill below monorepo scale | Skip. Borrow the *derived-predicate* idea as plain SQL views (e.g., precomputed `impact_3hop` view for hot symbols) |
| **CodeQL** (GitHub) | Compiles code into a relational DB; QL datalog queries; dataflow/taint semantics | Deep *semantics* (dataflow), still not intent | Yes (CLI) | Yes, but **license restricts use to OSS/GitHub contexts** — not embeddable in Apache-2.0 wcore | Skip as dependency (license + heavyweight extraction). Borrow the *"database snapshot as versioned CI artifact"* pattern and the idea that queries ship as a library (wcore: canned SQL views shipped with frames) |
| **Sourcetrail** | Clang/ctags-based indexer + GUI | Structure only | Yes | No (interactive GUI) | Discontinued 2021 (community forks semi-active). Only takeaway: demand exists for *visual* dependency exploration — a future `warden graph export --dot/--json` for visualization, not a dependency |
| **Embeddings+graph hybrids** — Microsoft **GraphRAG**, Aider's **repo-map** (tree-sitter + PageRank), Sourcegraph Cody context | LLM-summarized communities over a graph (GraphRAG); centrality-ranked symbol maps (Aider) | **GraphRAG is the only one that captures intent-like data** — LLM-written summaries stored per node/community. Aider ranks by importance, no intent | Yes | GraphRAG: expensive (full-corpus LLM pass); Aider: cheap | **Borrow both halves:** GraphRAG's *"LLM summary as a cached node attribute"* is exactly the §2 symbol-intent mechanism (but per-symbol slice, not full-corpus); Aider's PageRank-style centrality ranks which symbols deserve LLM intent passes first under a budget |

**Net recommendation:** stay on the prior report's tree-sitter + SQLite `GraphStore` (now doubly validated by codegraph's stack and by both "real graph infra" candidates — KuzuDB, stack-graphs — being archived within a year). Add from this survey: FTS5, route nodes, explore-grouped output, SCIP-style artifact lifecycle for CI, GraphRAG-style cached LLM summaries for intent, centrality-budgeted intent computation.

---

## 2. The Intent Layer — beyond "A calls B"

Two intent kinds, different lifecycles:

- **Symbol intent** — what a file/class/function is *for*. Slowly changing; invalidated when the symbol's body changes.
- **Change intent** — *why* a specific change happened. Immutable historical facts; append-only per commit.

wcore already computes intent at two granularities — project level (`ProjectPurposeDetector` synthesizes purpose + module map via LLM, cached in `.warden/cache/project_profile.json`, `project_purpose_detector.py:92-143`) and file level (triage FAST/MIDDLE/DEEP, `is_test` Y7 flag, `detected_framework`). The intent layer extends this to **symbol granularity** using the same pattern: deterministic signals first, one cheap cached LLM pass second.

### 2.1 Derivation — which signal feeds which field

**Layer A — deterministic role classifier (zero LLM, runs in the §3.4 build pass):**

| Signal | Source (already available) | Produces |
| :--- | :--- | :--- |
| Path patterns | `_TEST_PATH_PATTERNS` (`code_graph_builder.py:39-42`), plus `migrations/`, `examples/`, `scripts/`, `conftest`, generated-file headers | `role: test \| migration \| example \| script \| fixture \| generated` |
| AST shape | decorators metadata (already extracted into `SymbolNode.metadata`); `typer`/`click` command decorators; route decorators (Flask/FastAPI — taint catalog already knows them); `if __name__ == "__main__"`; pydantic/dataclass bases; `_MIXIN_NAME_RE` (`code_graph_builder.py:50`) | `role: cli_command \| route_handler \| entrypoint \| dto_model \| interface \| config` |
| Naming conventions | suffix/prefix lexicon: `*Service`, `*Repository`, `*Factory`, `*Adapter`, `get_/set_/build_/validate_` | `role` fallback + `tags` seed (e.g. `persistence`, `factory`) |
| Docstring head | first docstring line (already a column in §3.3 schema: `docstring_head`) | `intent_summary` fallback when no LLM pass has run |
| Graph position | fan-in/fan-out from `edges` (one SQL aggregate); reachability from entrypoints | `centrality` score → LLM-budget ranking; `tags += public_api` for high fan-in |

This layer alone answers "is this a test seeder or a banking handler" — the README §13 intent-driven-validation promise — deterministically.

**Layer B — LLM symbol-intent pass (one small call per symbol, cached forever):**

- Input: the `context_slicer` slice (~280 tokens, `context_slicer.py:7`) + Layer-A role + project purpose one-liner.
- Output (strict JSON, ~50 tokens): `{intent: "<one sentence — what this exists to do>", responsibility_tags: ["auth","retry","sql"], confidence}`.
- **Eligibility budget:** only non-trivial symbols (≥5 LOC, non-test, non-generated), processed in descending centrality order (Aider-style), capped by `graph.intent.max_llm_symbols`. Fast tier only (Ollama ≈ free/local; Groq pennies).
- **Cache key = `(fqn, body_hash)`** stored in the DB row itself — identical economics to the structural build: pay once, re-pay only for changed bodies. Never a full-repo pass per query; a full-repo *initial* pass on warden-core-sized code (~3k eligible symbols × ~350 tokens) ≈ ~1M fast-tier tokens — free on Ollama overnight, or skippable entirely (Layer A + docstrings still give useful answers).

**Layer C — change intent (per commit, append-only):**

| Signal | How | LLM? |
| :--- | :--- | :--- |
| Diff→symbol mapping | `--diff` mode **already parses added/changed line numbers per file** (README:552, the line-level filtering machinery); join changed ranges against `symbols.line_start/line_end` → the set of symbols touched by the commit | No |
| Commit message | Conventional-commit parse (`fix(crosspass): …` → `change_kind=fix, scope=crosspass`, head text → summary). Wcore's own history is conventional-commit clean — high-yield | No |
| PR context | In CI: `github.event` payload has PR title/body free of charge; locally: `gh pr view` when available | No |
| LLM change summary (optional) | For symbols whose change is non-trivial (>N changed lines): old slice + new slice + commit msg → `{intent: "why", change_kind, risk_note}` (~400 in / 60 out, fast tier) | Optional |

Deterministic Layer C runs *everywhere, always* (it's just git parsing). LLM Layer C is a local/nightly enrichment, policy-controlled (§3.3).

### 2.2 Storage — same GraphStore, two new tables (extends §3.3 schema)

```sql
-- Current-state intent: one row per symbol, invalidated by body_hash
CREATE TABLE symbol_intent (
  symbol_id INTEGER PRIMARY KEY REFERENCES symbols(id) ON DELETE CASCADE,
  role TEXT NOT NULL,              -- Layer A enum (always present)
  intent_summary TEXT,             -- Layer B one-liner (NULL until LLM pass; docstring_head fallback)
  tags TEXT NOT NULL DEFAULT '[]', -- JSON array: ["auth","sql","retry"]
  centrality REAL DEFAULT 0,       -- fan-in-based rank, drives LLM budget order
  source TEXT NOT NULL,            -- 'deterministic' | 'llm' | 'hybrid'
  body_hash TEXT NOT NULL,         -- cache key — recompute only when body changes
  model TEXT, computed_at TEXT
);

-- Historical change intent: append-only, versioned by commit (queryable over time)
CREATE TABLE change_intent (
  id INTEGER PRIMARY KEY,
  symbol_id INTEGER NOT NULL REFERENCES symbols(id) ON DELETE CASCADE,
  commit_sha TEXT NOT NULL,
  committed_at TEXT NOT NULL,
  change_kind TEXT,                -- feat|fix|refactor|perf|security|docs|chore (cc-parse or LLM)
  scope TEXT,                      -- conventional-commit scope
  intent_summary TEXT,             -- msg head (deterministic) or LLM "why"
  evidence TEXT NOT NULL,          -- JSON: {msg_head, pr:#, lines_changed, files}
  source TEXT NOT NULL,
  UNIQUE(symbol_id, commit_sha)
);
CREATE INDEX idx_change_intent ON change_intent(symbol_id, committed_at DESC);

-- codegraph-inspired: full-text search across names + intent
CREATE VIRTUAL TABLE graph_fts USING fts5(
  fqn, name, docstring_head, intent_summary, tags,
  content='', tokenize='porter unicode61'
);
```

Design notes: `symbol_intent` is *current truth* (cheap to keep consistent — CASCADE + body_hash); `change_intent` is *history* and survives symbol edits because rows are keyed by commit. Symbol deletion cascades history away with the symbol — acceptable, because change-intent for deleted code is recoverable from git and not worth dangling rows. The intent of a *module/file* is derived, not stored: `role` majority + tag union + the module symbol's own row — one GROUP BY.

### 2.3 Query surface and token math

New/extended MCP tools (same backend locally and in CI):

| Question | Call | Answer shape (token-bounded) |
| :--- | :--- | :--- |
| "What is module X for?" | `warden_intent {path or fqn}` | role, 1-sentence intent, tags, top symbols by centrality with their one-liners — **~80-150 tokens** |
| "Why did `verify_findings_async` last change?" | `warden_change_history {fqn, n:3}` | last n `change_intent` rows: kind, scope, summary, commit, date — **~60-120 tokens** |
| "Which symbols share this responsibility?" | `warden_shared_intent {query:"retry logic"}` | FTS5 over `intent_summary`+`tags` → ≤20 symbols + roles + files — **~150 tokens** |
| Task context, intent-enriched | `warden_task_context` (prior §3.6) | every symbol in the subgraph now carries `role` + one-liner — agent skips "let me read it to see what it does" reads |

**Token math vs. the naive path** (real example from this repo — "why did the crosspass suppression change, and what is the frame's join logic for?"):

| | Naive agent | Graph+intent agent |
| :--- | ---: | ---: |
| Why did it change? | `git log -p --follow` on 2 files ≈ 3-6k tokens of diff dump, plus reasoning to map hunks→functions | `warden_change_history` → 3 rows (e.g. `fix(crosspass): include taint source lines — regex finds f-string definition not call site`, commit `9ee9a8e`) ≈ **100 tokens** |
| What is it for? | read `frame.py` + `cross_file_taint_check.py` ≈ 10-15k tokens | `warden_intent` ×2 ≈ **250 tokens** |
| **Total** | **~15-20k tokens, 4-6 tool calls** | **~350 tokens, 2-3 tool calls** |

≈ **98% reduction** on intent-type questions — better than the structural-query savings (90-95%, prior §3.7) because the naive alternative (`git log -p` + whole-file reads) is even more wasteful than file reading. Build-side cost stays one-time-and-incremental: per commit, Layer C is pure git parsing, and Layer B re-runs only for the handful of symbols whose `body_hash` changed (5-20 fast-tier calls per typical commit).

**Downstream consumers inside wcore** (intent pays twice): the VerifierPanel's V3 intent-angle verifier (prior §4.2) reads `symbol_intent` instead of recomputing project context per finding; triage can promote `role=route_handler ∧ tags⊇{sql}` files to DEEP; SARIF findings gain a `warden:intent` property so PR reviewers see *"finding in: payment retry handler"*.

---

## 3. Local AND CI/CD — one graph, two environments

### 3.1 The invariant

`warden graph build | sync | status | query` behave **identically** everywhere; the only thing that differs per environment is *where the DB comes from* and *the LLM policy*. The DB is one file (`.warden/intelligence/graph.db`, WAL), which makes it trivially cache-able — this is the SCIP/CodeQL "index as artifact" pattern applied to a live, incrementally-updatable store.

```
LOCAL                                   CI (ephemeral runner)
─────                                   ─────
graph.db persists on disk               actions/cache restore (keyed below)
sync on: scan / pre-commit hook /         ├─ HIT  → warden graph sync   (PR diff only, seconds)
  MCP connect (hash reconciliation)       └─ MISS → warden graph build  (once, then cached)
intent: deterministic + LLM fast tier   intent: cached_only (default — see 3.3)
```

### 3.2 GitHub Actions integration (extends `action.yml`)

Today's action (composite; `action.yml:74-133`) does setup-python + pip install + `timeout 600 warden scan`. Add two steps before the scan:

```yaml
- name: Restore Warden graph
  uses: actions/cache@v4
  with:
    path: .warden/intelligence/graph.db
    # schema version busts stale formats; base SHA pins the content
    key: warden-graph-${{ env.GRAPH_SCHEMA }}-${{ runner.os }}-${{ github.event.pull_request.base.sha || github.sha }}
    restore-keys: |
      warden-graph-${{ env.GRAPH_SCHEMA }}-${{ runner.os }}-

- name: Build or sync graph
  shell: bash
  run: |
    # graph_meta.git_head records what the DB has seen (prior report §3.5);
    # sync computes git diff <stored_head>..HEAD and updates only that delta.
    warden graph sync --base "${{ github.event.pull_request.base.sha || 'HEAD~50' }}" \
      || warden graph build          # miss/corrupt → one full build
    warden graph status              # prints head, counts, intent coverage %, staleness
```

How the pieces interlock:

1. **Cache key = schema + OS + base SHA.** Exact hit when another PR already ran against the same base. The `restore-keys` prefix fallback returns the *nearest older* graph — and because the DB stores its own `git_head` (`graph_meta`, prior §3.5), `warden graph sync` self-heals from any restored state by diffing stored-head→HEAD. A stale cache is never wrong, only slightly slower.
2. **Checkout depth:** sync needs the commits between stored head and HEAD; document `fetch-depth: 0` (or ≥ PR depth) in the workflow snippet — same requirement `--diff`'s merge-base logic already has (README:547).
3. **Populating the cache from main (the baseline pattern):** wcore's Smart Baseline Autopilot already establishes "CI generates `baseline.json` on every merge to main" (README:573-574). Mirror it: a `push: main` (or nightly) workflow runs `warden graph build` + the LLM intent pass (this is where CI *may* spend tokens, §3.3) and saves the cache under the new main SHA. Every subsequent PR run is then a cache-hit + seconds-long sync. Optional belt-and-braces: `actions/upload-artifact` of `graph.db` (90-day retention) for cross-workflow download and debugging; a committed `warden-graph` branch is possible but **not recommended** (binary churn in git history; cache+artifact cover all needs).
4. **`--diff` + graph in one PR check:** `warden scan --diff` gets a pre-scan hook: graph sync runs first (same git plumbing, same merge-base), then the scan reuses the fresh graph for triage/evidence/verifier-panel, then changed-line→symbol mapping writes deterministic `change_intent` rows for the PR's commits. One git diff computation feeds all three consumers.
5. **Budgets.** Build: tree-sitter parsing of a 5k-file repo is tens of seconds single-pass (the AST phase already parallelizes); well inside the action's existing `timeout 600` envelope. Sync: proportional to PR size — typically <5s. Cache size: a graph.db for a 5k-file repo is tens of MB, far under the 10 GB/repo Actions cache quota. `warden graph status` prints build/sync wall-time so regressions are visible in CI logs.

### 3.3 CI token policy — consistent with VerifierPanel's `ci: fast_only` (prior §4.2)

```yaml
graph:
  intent:
    local: hybrid          # Layer A deterministic + Layer B/C LLM on fast tier
    main_ci: fast_only     # the merge-to-main/nightly graph build MAY spend fast-tier
                           # tokens (runner has GROQ_API_KEY etc.) to keep intent fresh
    pr_ci: cached_only     # DEFAULT for PR checks: ZERO LLM calls —
                           #   Layer A roles: always computed (free)
                           #   Layer B summaries: read from the cached DB
                           #   Layer C: conventional-commit parse + diff→symbol map (free)
                           # PR-new symbols degrade gracefully: role + docstring, NULL summary
```

Rationale: PR checks must be fast, deterministic, and runnable on forks without secrets — `cached_only` guarantees that, while main-branch builds (trusted context, secrets available) keep the intent layer fresh so PRs inherit it via the cache. This is the same severity-of-context asymmetry the VerifierPanel uses for CI (`ci: fast_only`), extended to the graph: **intent is *produced* where tokens are cheap and trusted (local, main), and *consumed* everywhere.**

### 3.4 Command parity matrix

| Command | Local | PR CI | Main/nightly CI |
| :--- | :--- | :--- | :--- |
| `warden graph build` | first run / `--force` | cache-miss fallback | scheduled full build + LLM intent pass |
| `warden graph sync` | scan/hook/MCP-connect triggered | restores→syncs PR delta | syncs since last build |
| `warden graph status` | staleness, intent coverage | logged for budget visibility | gates cache save (don't cache a failed build) |
| `warden graph query` / MCP tools | agent queries | available to PR-side agents (e.g. fix-suggestion bots) | — |

---

## 4. How this extends the WCORE-SOLUTIONS.md phases

No prior phase is invalidated; intent and CI land as increments on the same `GraphStore`:

| Phase (prior report §5) | Addition from this report |
| :--- | :--- |
| **1 — GraphStore on SQLite** | + `graph_fts` FTS5 table; + ROUTE nodes (framework-aware, codegraph-inspired); + `centrality` computation |
| **2 — Incremental sync** | + connect-time hash reconciliation (codegraph); + `graph_meta.git_head` already specced — now also the CI self-heal anchor |
| **3 — Multi-language extractors** | unchanged (intent Layer A is language-agnostic over the same symbols) |
| **4 — VerifierPanel** | V3 intent-verifier reads `symbol_intent` instead of ad-hoc project context — cheaper and more consistent |
| **5 — Token-context tools** | + `warden_intent`, `warden_change_history`, `warden_shared_intent`; `warden_task_context` enriched with roles/one-liners |
| **NEW 6 — Intent layer** | `symbol_intent` + `change_intent` tables; Layer A classifier in build pass; Layer B budgeted LLM pass; Layer C git-parse on sync. ~1-2 wks after Phase 2 |
| **NEW 7 — CI portability** | `actions/cache` steps in `action.yml`; main-branch graph workflow (baseline-autopilot pattern); `graph.intent` policy knobs; `--diff`↔sync unification. ~1 wk, parallel to 6 |

Acceptance gates: (Phase 6) intent queries answer the three §2.3 question types in ≤200 tokens with zero file reads, corpus-style benchmark per codegraph's methodology; (Phase 7) PR run on cache-hit adds ≤10s wall-time and **zero** LLM calls with `pr_ci: cached_only`.

---

## Sources

- codegraph: [github.com/colbymchenry/codegraph](https://github.com/colbymchenry/codegraph) (README: tree-sitter, SQLite+FTS5+WAL, MCP tools, ~16% cheaper / ~58% fewer tool calls, v0.9.9 June 2026)
- stack-graphs archived: [github.com/github/stack-graphs](https://github.com/github/stack-graphs) (archived Sept 9, 2025) · concept: [GitHub blog — Introducing stack graphs](https://github.blog/open-source/introducing-stack-graphs/) · [arXiv:2211.01224](https://arxiv.org/pdf/2211.01224)
- KuzuDB archival (prior report, constraint maintained): [The Register](https://www.theregister.com/2025/10/14/kuzudb_abandoned/)
- SCIP: [github.com/sourcegraph/scip](https://github.com/sourcegraph/scip) · Glean: [glean.software](https://glean.software/) · CodeQL: [codeql.github.com](https://codeql.github.com/) · GraphRAG: [github.com/microsoft/graphrag](https://github.com/microsoft/graphrag) · Aider repo-map: [aider.chat/docs/repomap.html](https://aider.chat/docs/repomap.html)
- GitHub Actions cache: [docs.github.com — caching dependencies](https://docs.github.com/en/actions/using-workflows/caching-dependencies-to-speed-up-workflows) (10 GB/repo quota)
- Repo evidence: `action.yml:74-133` (no graph caching today; `timeout 600` budget) · `project_purpose_detector.py:92-143` (existing project-level LLM intent, cached) · `code_graph_builder.py:39-50` (test/mixin patterns reusable as Layer-A signals) · `context_slicer.py:7` (~280-token slices feeding Layer B) · README:552 (line-level diff parsing reusable for change→symbol mapping) · README:573 (baseline-on-main CI pattern mirrored for the graph)
