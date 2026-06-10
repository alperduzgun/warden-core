# WCORE Solutions Report

**Date:** 2026-06-11 · **Branch:** `feat/context-aware-rebuild` · **Scope:** read-only research & design (no code changes)

This report covers four things: (1) what warden-core promises, (2) what is missing to deliver it end-to-end, (3) a design for a token-efficient, queryable code graph (KuzuDB evaluation included), and (4) a multi-agent false-positive verification loop (the "jerico pattern") integrated into the pipeline.

---

## 1. The Promise

In my own words, from `README.md` and `docs/PIPELINE_REFERENCE.md`:

**warden-core is a local-first, AI-native quality gate that stands between AI-generated code and your repository.** It promises to:

1. **Validate LLM-generated code deterministically first, intelligently second.** A pipeline of 11 phases (Pre-Analysis → Triage → LSP Audit → Analysis → Classification → 13 validation frames → LSP Diagnostics → LLM Verification → Fortification → Cleaning → Baseline filter) catches security flaws (SQLi, XSS, secrets, phantom packages…), architectural drift, dead code, and resilience gaps — across 4 language tiers (Python/JS-TS full AST+taint, Go/Java standard, Kotlin/Dart basic, Swift/C/Ruby/PHP regex-only) (README:40-47).

2. **Be the "Head Engineer that guides the Mechanic."** Instead of letting an LLM "grope" through a codebase with grep, Warden performs deterministic taint analysis and **context slicing** and hands the LLM *only the 30-line vulnerable slice* (README:65-67). This is the token-efficiency promise.

3. **Provide Zero-Hallucination Audit Context** (README §15): a deterministic, three-layer code map — file-level `DependencyGraph`, AST-derived symbol `CodeGraph` (inheritance, calls, mixins), LSP-validated chains — queryable by agents via `warden audit-context` and MCP tools (`warden_get_audit_context`, `warden_query_symbol`).

4. **Keep false positives near zero** via a layered defense: heuristic filters → suppression rules → LLM "judge" Verification phase → learning loop (`warden feedback`, `--report-fp`, `--auto-improve`) → baseline autopilot. v2.6.0 claims 99.5% FP reduction on self-scan (CLAUDE.md).

5. **Run anywhere, privately, cheaply.** Local LLM tiers (Claude Code CLI, Codex CLI, Ollama/Qwen) with cloud fallback, parallel fast-tier racing, hash-based caching ("95% reduction in redundant LLM calls"), `--diff` incremental scans, SARIF/GitHub Code Scanning native integration, and a one-line GitHub Action (`uses: alperduzgun/warden-core@v1`).

6. **Self-improve.** Corpus-based F1 evaluation (`warden corpus eval`), autoimprove loops that propose and validate FP-suppression patterns, and self-scanning.

The identity is "Hybrid Architecture Guardian": local + deterministic-first + project-purpose-aware, vs. cloud review bots.

---

## 2. Gap Analysis — what's needed to actually deliver

The foundation is real: the pipeline runs, 13 frames exist, the intelligence layer exists, MCP tools exist. The gaps below are what separates the README's promises from end-to-end reality, ordered by severity.

### G1 — Scoped scans destroy the project-wide intelligence graph (broken wiring, critical)

`PreAnalysisPhase` builds the `CodeGraph` **from the AST cache of the files in the current scan scope** and then saves it **unconditionally** over `.warden/intelligence/`:

- `src/warden/analysis/application/pre_analysis_phase.py:584-588` — `saver.save_code_graph(code_graph)` / `save_gap_report(gap_report)` with no merge, no scope check.
- Evidence in this working tree: `.warden/intelligence/code_graph.json` is **581 bytes — 1 node, 1 edge** (a previous demo-scan of one file wiped the full-repo graph).

Consequence: `warden audit-context`, `warden_query_symbol`, and `warden_graph_search` (the §15 "Zero-Hallucination Audit Context" promise) silently serve a stale or near-empty graph after any sub-directory or `--diff` scan. **This is the single most important wiring fix** — and it is also the root cause that motivates the incremental graph design in §3.

### G2 — The symbol graph is Python-only

`src/warden/analysis/services/code_graph_builder.py:98-101` skips every non-Python file ("K3: Python-first"). The README's language table promises Tier-1 AST support for JS/TS and Tier-2 for Go/Java; tree-sitter parsers for all of these are already wired in `src/warden/ast/`. The graph layer never consumes them, so audit context, orphan detection, and impact analysis are blind outside Python.

### G3 — No incremental graph maintenance

Every scan rebuilds the graph from scratch from the in-memory AST cache (60s timeout at `pre_analysis_phase.py:525-526`). `warden refresh --quick` exists (`src/warden/cli/commands/refresh.py`) but still `rglob`s the whole tree and regenerates module intelligence, not the symbol graph. There is no file-hash-based node/edge invalidation. The README's "Semantic Hashing / Reflexes" promise covers scan caching, not the graph.

### G4 — Graph queries don't scale and persistence is JSON

- `CodeGraph.who_uses()` is an **O(E) linear scan over a Python list** per call (`src/warden/analysis/domain/code_graph.py:113-122`); `get_dependency_chain()` re-scans all edges per BFS step (`code_graph.py:150`).
- Persistence is one Pydantic-serialized JSON blob (`intelligence_saver.py`), loaded fully into memory by every consumer (MCP adapter caches it at `audit_adapter.py:73`).
- Fine at 1-5k symbols; degrades hard at 50k+ (warden-core itself is ~3,900 test files + src). No indexes, no partial loads, no cross-process concurrency story.

### G5 — CALLS edges are name-resolved, not semantically resolved

Call edges are created by matching short names during AST traversal (`code_graph_builder.py:360`). Cross-file calls to same-named functions are ambiguous or unresolved ("K3 unresolved markers"). The LSP `ChainValidation` layer (`code_graph.py:288-322`) is designed to confirm edges but is optional and best-effort (`lsp_available: false` in the current `chain_validation.json`). Impact analysis built on these edges over- and under-reports.

### G6 — The FP-killer (Verification) is a single judge, and it's off in CI

- `FindingVerificationService` is **one LLM, one prompt, one pass** (`src/warden/analysis/services/finding_verifier.py:34-45`): accept threshold 0.55, and on LLM failure a **fallback confidence of 0.5 that silently passes findings through**.
- CI mode disables verification entirely (`pipeline_phase_runner.py:172-180` sets `enable_issue_validation = False`) — so the README's "PR annotations, noise to zero" promise runs **without** the FP filter exactly where users see findings. §4 addresses this.

### G7 — Release/distribution hygiene

- **Version drift:** `pyproject.toml:7` says `3.0.0`; `docs/CHANGELOG.md` tops out at `2.5.0` (CLAUDE.md references 2.6.0). Users cannot tell what they are running.
- **GitHub Action not on the Marketplace** (issue #506, P1) while the README's primary install path is `uses: alperduzgun/warden-core@v1` (README:694).
- **Rust extension is optional with silent fallback** (`discoverer.py:141-147`); no published wheel matrix is evident, so most pip installs run the slower Python discovery path while the README leads with "Python/Rust engine."
- `--diff` rename path mismatch open (issue #522) directly undermines the documented rename-handling behavior (README:553).

### G8 — Promised "memory/brain" features are thin or optional

- **Vector search** ships as an optional extra — `pip install .[semantic]` (`src/warden/cli/commands/search.py:20-24`); the architecture section markets "Local Vector DB + Knowledge Graph" while the roadmap admits Vector Search is roadmap (README:904 vs 876).
- **Knowledge Graph "Facts"** reduce to `MemoryManager` key-value scan memory (`src/warden/memory/application/memory_manager.py`) — there is no fact graph.
- **Warden Hub** exists (registry defaults to `https://github.com/Appnova-EU-OU/warden-hub.git`, reachable) but the community-frames story (PyPI frames, `~/.warden/frames/`) has no discoverable catalog of third-party frames yet.

### G9 — GraphQueryService serves only 3 finding types

The evidence collector that feeds graph context into LLM verification handles only `orphan_file`, `unreachable`, `missing_mixin_impl` (`src/warden/analysis/services/graph_query_service.py:23-29`). Security findings — the highest-FP category — get no graph evidence today. (§4 fixes this.)

**Bottom line:** to "fulfill the promise end-to-end" the project needs: (1) a durable, project-wide, incrementally-maintained graph that scoped scans cannot clobber (G1-G5), (2) a verification layer that actually guards CI and resists single-judge error (G6, G9), and (3) release hygiene (G7).

---

## 3. Token-Efficient Codebase Understanding — Scan Once, Query Forever

### 3.1 What exists (build on it, don't replace it)

Warden already has 80% of the *conceptual* machinery and 20% of the *infrastructure*:

| Asset | Location | State |
| :--- | :--- | :--- |
| Symbol nodes/edges model (FQN-keyed, test flags, TYPE_CHECKING) | `analysis/domain/code_graph.py` | Solid schema, weak storage |
| AST→graph extractor | `analysis/services/code_graph_builder.py` | Python-only, full rebuild |
| File-level dependency graph | `analysis/application/dependency_graph.py` | Works |
| Context slicer ("~280 tokens instead of ~1800") | `analysis/services/context_slicer.py:1-8` | Works, underused |
| Query surface (CLI + MCP: `who_uses`, `callers`, `callees`, `dependency_chain`, fuzzy search) | `cli/commands/audit_context.py`, `mcp/.../audit_adapter.py` | Works, reads stale JSON |
| LSP chain validation | `lsp/audit_service.py` | Optional |

So the design is: **keep the domain model and query surface; replace the storage engine and the build/sync lifecycle.**

### 3.2 Storage engine evaluation

**Important fact discovered during research: KuzuDB was archived in October 2025.** Kùzu Inc. abandoned the MIT-licensed repo (the team was acqui-hired by Apple); the community is split across forks — [Vela-Engineering/kuzu](https://github.com/Vela-Engineering/kuzu) (AI-agent-memory focus, multi-writer), Kineviz **bighorn**, and **LadybugDB** ([The Register](https://www.theregister.com/2025/10/14/kuzudb_abandoned/), [gdotv landscape overview](https://gdotv.com/blog/kuzu-legacy-embedded-graph-database-landscape/)). None of the forks has yet earned "safe default dependency" status for an Apache-2.0 tool that promises offline-first stability.

| Option | Strengths | Weaknesses for wcore | Verdict |
| :--- | :--- | :--- | :--- |
| **KuzuDB (or fork)** — embedded property-graph, Cypher, columnar | Real graph semantics: variable-length paths (`*1..5`), shortest-path, pattern matching in one query; vector + FTS built in (could absorb `semantic_search/`); zero server | **Upstream archived**; fork churn risk; new binary dep on every platform (conflicts with the existing "zero new dependencies" philosophy stated in `code_graph.py:5`); 30-50 MB wheel | Optional backend, not default |
| **tree-sitter + SQLite** (codegraph-style relational index) | tree-sitter is already a wcore dependency for 7 languages; **`sqlite3` is stdlib — zero new deps**; recursive CTEs handle k-hop traversal; indexes make `who_uses` O(log n); WAL mode = safe concurrent readers (MCP server + CLI); single `.warden/intelligence/graph.db` file; trivially incremental (DELETE by file_id + re-INSERT) | Multi-hop Cypher-style queries are clumsier (recursive CTE boilerplate); no built-in shortest-path | **Recommended default** |
| **Embeddings/RAG index** (existing `semantic_search/`) | Great for "find code *like* this"; already half-built | **Cannot answer structural questions** ("what calls X?" is a precise graph query, not a similarity query); hallucination-prone retrieval; embedding refresh cost per change | Complement, not substitute |
| **LSP-based (query language server live)** | Most semantically precise (real type resolution) | Requires a running server per language; cold-start seconds-to-minutes; per-query latency; flaky availability (current `chain_validation.json`: `lsp_available: false`) | Keep as **edge validator**, not primary store |

**Recommendation: tree-sitter + SQLite as the default `GraphStore` backend, behind a small interface, with a Kuzu-fork backend as an optional extra (`pip install warden-core[graph-kuzu]`) for users who want Cypher and 100k+-symbol monorepos.** Rationale:

1. It matches wcore's identity — offline-first, zero-infra, dependency-light, Beta-stage stability over feature flash.
2. wcore's queries are shallow (1-5 hops, capped at depth 10 in `audit_adapter.py:47`); recursive CTEs at this depth are fast and simple. Nothing in the current query surface needs Cypher.
3. The KuzuDB governance situation is unresolved; an abstraction layer means wcore can adopt a winning fork later without rework. (If a fork is chosen today, Vela's is the most active and targets exactly this use case — agent memory graphs.)

### 3.3 Schema (SQLite default backend)

```sql
-- .warden/intelligence/graph.db
PRAGMA journal_mode=WAL;

CREATE TABLE files (
  id INTEGER PRIMARY KEY,
  path TEXT UNIQUE NOT NULL,          -- relative to project root
  language TEXT NOT NULL,             -- python|javascript|go|...
  content_hash TEXT NOT NULL,         -- reuse Rust engine sha2 from discovery
  is_test INTEGER DEFAULT 0,
  parsed_at TEXT, parse_status TEXT   -- ok|unparseable (GapReport O6)
);

CREATE TABLE symbols (
  id INTEGER PRIMARY KEY,
  fqn TEXT UNIQUE NOT NULL,           -- "src/warden/llm/config.py::Config" (K1 preserved)
  name TEXT NOT NULL,
  kind TEXT NOT NULL,                 -- class|function|method|mixin|interface|module
  file_id INTEGER NOT NULL REFERENCES files(id) ON DELETE CASCADE,
  line_start INTEGER, line_end INTEGER,
  signature TEXT,                     -- "def verify(findings: list, ctx) -> list"
  docstring_head TEXT,                -- first line only — cheap context
  metadata TEXT                       -- JSON: decorators, bases, ...
);
CREATE INDEX idx_symbols_name ON symbols(name);
CREATE INDEX idx_symbols_file ON symbols(file_id);

CREATE TABLE edges (
  id INTEGER PRIMARY KEY,
  source_id INTEGER NOT NULL REFERENCES symbols(id) ON DELETE CASCADE,
  target_id INTEGER,                  -- NULL when unresolved (K3 marker survives)
  target_fqn_hint TEXT,               -- raw name for later re-resolution
  relation TEXT NOT NULL,             -- defines|inherits|implements|calls|imports|re_exports
  runtime INTEGER DEFAULT 1,          -- Y6 TYPE_CHECKING flag
  lsp_confirmed INTEGER DEFAULT 0,    -- ChainValidation result lands here
  src_file_id INTEGER NOT NULL REFERENCES files(id) ON DELETE CASCADE
);
CREATE INDEX idx_edges_target ON edges(target_id, relation);
CREATE INDEX idx_edges_source ON edges(source_id, relation);

CREATE TABLE graph_meta (key TEXT PRIMARY KEY, value TEXT);  -- schema_version, last_full_build, git_head
```

Equivalent Kuzu DDL for the optional backend (same logical model):

```cypher
CREATE NODE TABLE Symbol(fqn STRING PRIMARY KEY, name STRING, kind STRING,
                         file STRING, line INT64, signature STRING);
CREATE NODE TABLE File(path STRING PRIMARY KEY, hash STRING, language STRING);
CREATE REL TABLE CALLS(FROM Symbol TO Symbol, runtime BOOLEAN, lsp_confirmed BOOLEAN);
CREATE REL TABLE INHERITS(FROM Symbol TO Symbol);
CREATE REL TABLE IMPORTS(FROM File TO File);
CREATE REL TABLE DEFINES(FROM File TO Symbol);
-- "what does changing Y affect" in one line:
-- MATCH (s:Symbol)-[:CALLS*1..4]->(t:Symbol {fqn: $y}) RETURN DISTINCT s.fqn, s.file;
```

### 3.4 Build — once, project-wide, decoupled from scan scope

New lifecycle (fixes G1/G2):

1. **`warden graph build`** (new subcommand; also runs inside `warden init --intel`): Rust discovery enumerates *all* project files (not scan scope) → tree-sitter parses per language → **per-language extractors** emit symbols + edges. The Python extractor is today's `CodeGraphBuilder` logic; JS/TS/Go/Java extractors are new but mechanical — tree-sitter queries for `function_declaration`, `class_declaration`, `call_expression`, `import_statement` per grammar already vendored in `src/warden/ast/`.
2. **Resolution pass:** name→FQN resolution within file, then within imports, else store `target_fqn_hint` with `target_id = NULL` (explicit "unresolved", queryable — better than today's silent ambiguity).
3. **Write in one transaction per file** (file row + its symbols + its outgoing edges). A 5k-file repo builds in well under a minute; SQLite inserts are not the bottleneck, tree-sitter parsing is, and that's already parallelized in the AST phase.
4. **Scan-time rule change:** `PreAnalysisPhase` **never writes the project graph from a scoped scan**. It *updates* rows only for files it parsed (their hashes changed anyway) and *reads* the rest. `IntelligenceSaver.save_code_graph` JSON export remains as a read-only snapshot for `audit-context --format markdown`, generated *from* the DB.

### 3.5 Incremental sync — update on diff, never full re-scan

Trigger points (all already exist as hook sites):

- `warden scan --diff` start, `warden refresh --quick`, the existing Claude Code `PostToolUse`/pre-commit hook, or an MCP `warden_graph_sync` call.

Algorithm (per changed file, ~10-50 ms each):

```
changed = git diff --name-only <last_synced_head>...HEAD
        + git status untracked/modified           # same merge logic scan --diff already has (README:545-551)
for f in changed:
    if deleted(f):  DELETE FROM files WHERE path=f          # CASCADE removes symbols+edges
    elif hash(f) != files.content_hash:
        parse f with tree-sitter                              # single file, ms-scale
        BEGIN; DELETE symbols/edges WHERE src_file_id=f; re-INSERT; COMMIT
re-resolve: UPDATE edges SET target_id=… WHERE target_id IS NULL
            AND target_fqn_hint IN (names defined by changed files)   # heals dangling refs
UPDATE graph_meta SET value=<HEAD> WHERE key='git_head'
```

Key properties: file-granular invalidation (a 1-file commit touches 1 file's rows), dangling-edge healing makes rename/move safe, and `content_hash` reuses the Rust engine's existing sha2 output so unchanged files cost one hash comparison. LSP `ChainValidation`, when available, asynchronously flips `lsp_confirmed` on CALLS edges — confidence metadata, never a blocker.

### 3.6 Query surface — what an agent asks instead of reading files

Extend the existing MCP adapter (`audit_adapter.py`) and `warden audit-context`; same tool names, new backend:

| Agent question | Tool call | Returns (token-bounded) |
| :--- | :--- | :--- |
| "What calls `verify_findings_async`?" | `warden_query_symbol {query_type: callers, fqn}` | ≤50 caller FQNs + signatures + file:line |
| "What breaks if I change `PipelineConfig`?" | `warden_impact {fqn, depth: 3}` *(new)* | Reverse-traversal subgraph: affected symbols grouped by file, test files flagged (Y7) |
| "Give me the dependency slice for this task" | `warden_task_context {files: [...], depth: 2}` *(new)* | Merged subgraph around the task's files: symbols, edges, signatures, plus `context_slicer` snippets for the focal symbols only |
| "Show me the vulnerable function" | `warden_slice {fqn}` *(new, wraps `context_slicer`)* | Function body + caller/callee signatures + imports (~280 tokens, `context_slicer.py:7`) |
| "Find auth-related symbols" | `warden_graph_search {pattern}` (exists) | ≤20 fuzzy matches |

Impact query in SQLite (recursive CTE, depth-capped — replaces the O(E)-per-step Python BFS in `code_graph.py:134-156`):

```sql
WITH RECURSIVE affected(id, depth) AS (
  SELECT id, 0 FROM symbols WHERE fqn = :target
  UNION
  SELECT e.source_id, a.depth + 1
  FROM edges e JOIN affected a ON e.target_id = a.id
  WHERE a.depth < :max_depth AND e.relation IN ('calls','inherits','implements','imports')
)
SELECT DISTINCT s.fqn, s.signature, f.path, s.line_start, f.is_test
FROM affected a JOIN symbols s ON s.id = a.id JOIN files f ON f.id = s.file_id;
```

### 3.7 Token economics — why this pays for itself immediately

Baseline (naive agent on a task touching `finding_verifier.py`, 679 lines):

| Step | Naive agent | Graph-backed agent |
| :--- | ---: | ---: |
| Locate relevant code | grep + read 3-5 candidate files ≈ 2,500 lines | `warden_graph_search` + `callers` ≈ **40 lines of structured output** |
| Understand impact | read every importer (frame_runner, phase_runner, executors…) ≈ 1,500+ lines | `warden_impact depth=3` ≈ **60 lines** |
| Get working context | full file (679 lines ≈ 8k tokens) | `warden_slice` ≈ **280 tokens** (`context_slicer.py:7`) |
| **Per-task input** | **~45-60k tokens** | **~2-4k tokens** |

That is a **90-95% reduction per agent task**, consistent with the slicer's own measured 280-vs-1800 ratio, and it compounds: the graph is built once (one parse of the repo, zero LLM tokens — `code_graph_builder.py:5` "Zero LLM cost") and every subsequent agent task, verifier panel call (§4), and `audit-context` export reads slices instead of files. Re-reads across sessions cost nothing because the DB persists; the naive agent pays full price every session.

It also feeds wcore's *own* pipeline: triage can use graph centrality to pick DEEP files, FuzzFrame can target high-fan-in functions, and the verifier panel (§4) gets cheap structural evidence.

---

## 4. Multi-Agent False-Positive Checking (jerico pattern)

### 4.1 Today's single judge and its failure modes

`FindingVerificationService` (`analysis/services/finding_verifier.py`) is one LLM with one prompt: heuristic filter → cache → category-parallel single-pass verification, accept at confidence ≥ 0.55 (`finding_verifier.py:45`), and **on LLM failure findings pass through at fallback confidence 0.5** (`finding_verifier.py:41`) — i.e., the worst case for a flaky local model is "everything is a finding." One model's blind spot (e.g., Qwen-7B misreading an ORM call) is systematically uncorrectable, and CI mode turns the judge off entirely (G6).

### 4.2 Design: VerifierPanel — N independent angles, agreement rule, tiebreaker

**Placement:** inside the existing Verification phase (3.5), replacing the single `_verify_one` call for *panel-eligible* findings. Everything upstream (heuristic alpha filter, high-precision exemptions at `finding_verifier.py:126-140`, cache) stays — the panel only sees findings that today would go to the single judge. New module: `src/warden/analysis/services/verifier_panel.py`.

**Independence is the whole point.** Three verifiers, each differing on *all three* axes — evidence package, persona/prompt, and (where available) model:

| Verifier | Angle | Evidence package | Prompt asks | Preferred tier |
| :--- | :--- | :--- | :--- | :--- |
| **V1 Exploitability** | "Is this *actually* dangerous?" | `context_slicer` slice of the flagged function + taint path from `context.taint_paths` | Trace source→sink; is input attacker-controlled? Is there a sanitizer on the path? | fast tier (Ollama/Groq) |
| **V2 Reachability/Structure** | "Does this code even run, and who calls it?" | Graph evidence: callers (`who_uses`), test-only flag, framework entry-point info — `GraphQueryService` extended beyond its current 3 gap types (`graph_query_service.py:23-29`) | Is the flagged symbol reachable from non-test code? Is this dead/example/generated code? | fast tier |
| **V3 Intent/Context** | "Is this appropriate *for this project*?" | Project purpose (ProjectContext), file role (test seeder? migration? corpus file?), suppression history, `learned_patterns.yaml` priors | Would a senior reviewer of *this* project flag this? (the README §13 intent promise, finally enforced) | smart tier (claude_code/cloud) |

Each returns strict JSON: `{verdict: TP|FP|UNCERTAIN, confidence: 0-1, rationale: ≤2 sentences}`. No verifier sees another's output (no anchoring). When only one provider is available, independence degrades gracefully to prompt/evidence diversity + temperature jitter — weaker, but still breaks single-prompt blind spots.

**Agreement rule (jerico-style):**

```
votes = [V1, V2, V3]                    # UNCERTAIN counts as half-vote toward FP for severity<HIGH,
                                        # toward TP for severity>=HIGH (fail-safe asymmetry)
3/3 TP                  → CONFIRM, confidence = mean(conf)
3/3 FP                  → SUPPRESS + auto-log to learning loop corpus
                          (feeds --report-fp pipeline: .warden/corpus/<project>_panel_fp.py)
2/1 with mean conf ≥0.70 → majority wins; minority rationale attached to finding metadata
2/1 with mean conf <0.70,
any UNCERTAIN majority,
or 1/1/1               → TIEBREAKER
```

**Tiebreaker:** one smart-tier call (existing routing: `routing.smart_tier`) that — unlike the panelists — sees *everything*: the finding, all three rationales, the code slice, and the graph evidence. Its verdict is final; its confidence is capped at 0.85 (a contested finding is never "certain"). If the tiebreaker itself fails → **fail-safe by severity**: CRITICAL/HIGH findings pass through flagged `panel_status: contested` (never silently dropped — fixes the 0.5-fallback hole); MEDIUM/LOW are suppressed as probable noise.

**Cost control** (this must not triple LLM spend):

1. Panel only runs on findings the single judge would have seen anyway (post-heuristic, post-cache, non-high-precision) — on a typical scan that is the minority of findings (`_HIGH_PRECISION_SOURCES` exempt regex/ast/rust findings, `finding_verifier.py:26`).
2. V1/V2 run on the fast tier (~0.7s Ollama, near-zero cost); only V3 + tiebreakers hit smart tier. Expected smart-tier call count ≈ old single-judge count; fast-tier adds 2 cheap calls per finding.
3. Panel verdicts are cached by `(finding_fingerprint, code_hash)` in the existing verification cache — repeat scans pay zero.
4. Config knobs in `.warden/config.yaml`:

```yaml
verification:
  panel:
    enabled: true            # false → legacy single judge
    verifiers: 3             # 1 = legacy behavior
    agreement: majority      # or: unanimous (paranoid mode for crypto-wallet purpose)
    tiebreaker_tier: smart
    max_panel_findings: 50   # budget cap per scan; overflow → single judge
    ci: fast_only            # NEW: in CI run V1+V2 (deterministic-ish, local) — fixes G6
                             # instead of disabling verification wholesale
```

**Workflow integration:**

- *Pipeline:* Verification phase 3.5 → panel → confirmed findings carry `panel_votes` metadata into SARIF (`properties.warden:panelVotes`), so GitHub annotations show "3/3 verifiers agree" — a trust signal no competitor surfaces.
- *Learning loop:* unanimous-FP suppressions auto-append to the FP corpus and can trigger `--auto-improve`, so the panel doesn't just filter noise — it *teaches the pattern layer*, permanently cheapening future scans (the same finding never reaches the panel twice).
- *Corpus eval:* add `warden corpus eval --panel` to measure panel F1 vs single-judge F1 on `verify/corpus/` — the accept gate for rollout is "panel F1 ≥ single-judge F1 AND FP rate strictly lower."
- *Agent-proposed changes:* the same `VerifierPanel` class is exposed as MCP tool `warden_verify_finding` so an external agent (e.g., a Claude Code session proposing a fix) can submit its own claim for independent verification before acting — the jerico use case verbatim.

---

## 5. Phased Implementation Path

| Phase | Scope | Key deliverables | Effort |
| :--- | :--- | :--- | :--- |
| **0 — Stop the bleeding** | G1, G7 | Guard `IntelligenceSaver` writes (skip/merge when scan scope < project); align `pyproject` ↔ CHANGELOG; publish Action to Marketplace (#506) | days |
| **1 — GraphStore on SQLite** | G3, G4 | `GraphStore` interface + SQLite backend (schema §3.3); port `CodeGraph` queries to SQL; `warden graph build` command; MCP adapter reads DB; JSON export becomes derived artifact | 1-2 wks |
| **2 — Incremental sync** | G3 | Hash+git-diff invalidation (§3.5), dangling-edge healing, hook/MCP sync triggers; `warden graph status` | ~1 wk |
| **3 — Multi-language extractors** | G2, G5 | JS/TS extractor first (Tier-1 promise), then Go/Java via existing tree-sitter grammars; LSP confirmation writes `lsp_confirmed` | 2-3 wks |
| **4 — VerifierPanel** | G6, G9 | `verifier_panel.py`, extended `GraphQueryService` evidence for security findings, agreement rule + tiebreaker, `ci: fast_only` mode, corpus A/B gate (`--panel`), SARIF vote metadata | 2 wks |
| **5 — Token-context tools** | promise §2 | `warden_impact`, `warden_task_context`, `warden_slice` MCP tools; `audit-context` markdown fed from DB; optional `[graph-kuzu]` extra if a fork stabilizes | 1-2 wks |

Phases 1-2 and 4 are independent and can run in parallel. Phase 4's panel gets sharper as Phase 3 lands (better graph evidence), but does not block on it.

---

## Sources

- Repo evidence: file:line citations inline throughout (all verified on branch `feat/context-aware-rebuild`, 2026-06-11).
- KuzuDB status: [The Register — "KuzuDB graph database abandoned"](https://www.theregister.com/2025/10/14/kuzudb_abandoned/) · [BigGo — KuzuDB suddenly archived](https://biggo.com/news/202510130126_KuzuDB-embedded-graph-database-archived) · [kuzudb/kuzu (archived)](https://github.com/kuzudb/kuzu) · [Vela-Engineering/kuzu fork](https://github.com/Vela-Engineering/kuzu) · [G.V() — Kuzu's legacy & embedded graph DB landscape](https://gdotv.com/blog/kuzu-legacy-embedded-graph-database-landscape/)
- SQLite recursive CTEs (k-hop traversal): https://sqlite.org/lang_with.html · tree-sitter: https://tree-sitter.github.io/
