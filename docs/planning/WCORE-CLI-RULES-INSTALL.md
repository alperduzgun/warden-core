# WCORE DX Surface: CLI · Installation · Rules & Frames Authoring

**Date:** 2026-06-11 · **Scope:** read-only research & design · **Complements:** `docs/ROADMAP.md` (ratified engine roadmap: SQLite GraphStore, intent layer, VerifierPanel) — the engine is how warden thinks; this document is how users drive and extend it.

---

## 1. CLI Today — Current State (evidence-cited)

### 1.1 Command inventory

Entry point: `[project.scripts] warden = "warden.main:main"` (`pyproject.toml:83-84`). Registry: `src/warden/main.py:93-118`.

| Kind | Commands |
| :--- | :--- |
| Top-level (14) | `scan`, `init`, `version`, `chat`, `status`, `search`, `index`, `install`, `doctor`, `update`, `refresh`, `ci-config`, `audit-context` |
| Sub-apps (11) | `serve`, `baseline`, `feedback`, `ci`, `config`, `context`, `codex`, `workflow`, `rules`, `hooks`, `corpus` |

A second, *separate* command surface exists inside `warden chat`: slash commands (`/scan`, `/analyze`, `/rules`), `@file` injection, `!shell`, and **TOML-based custom commands** (`docs/COMMAND_SYSTEM.md:1-145`). It is not integrated with the rules/frames system.

### 1.2 What's confusing, inconsistent, or missing

1. **`scan` flag sprawl: 30 options on one command** (`src/warden/cli/commands/scan.py:360-402`), including five `--auto-improve-*` flags (`scan.py:397-401`) that form a hidden sub-workflow inside scan. Discoverability of the useful core (`--diff`, `--level`, `--plan`, `--frame`) drowns in tuning knobs.
2. **Documented commands that don't exist.** `docs/CUSTOM_FRAMES.md` Quick Start instructs `warden frame create redis-security` — there is **no `frame` command anywhere in the CLI** (no match in `src/warden/cli/`; not registered in `main.py:93-118`). The single most important extensibility entry point is documentation fiction.
3. **Config-file identity crisis.** The global error-handler hints reference `warden.yaml` (`main.py:180-186`: "check warden.yaml manually"), the README and config module use `.warden/config.yaml`, rules load from `.warden/rules.yaml` *or* `.warden/rules/` (`src/warden/rules/infrastructure/yaml_loader.py:26-27, 337-349`), while `docs/RULE_CREATION_GUIDE.md:109` points at `.warden/rules/root.yaml` and `.warden/rules/{language}/`. Four different answers to "where do I put my rule."
4. **Shell completion is disabled** — `typer.Typer(..., add_completion=False)` (`main.py:88`). For a 25-command CLI this is a one-line fix being left on the table.
5. **Lifecycle-verb ambiguity:** `install` (frames from Hub), `update` (self-update), `refresh` (intelligence regen) — three near-synonyms with disjoint meanings, all top-level, none namespaced.
6. **Inconsistent grouping:** semantic search gets two top-level commands (`search`, `index`) while heavier systems (`corpus`, `rules`) are sub-apps; `audit-context` and `ci-config` are kebab-case top-levels where sibling functionality lives under sub-apps.
7. **Docs language split:** `RULE_CREATION_GUIDE.md` is Turkish; `CUSTOM_FRAMES.md` / `USER_GUIDE_PRE_POST_RULES.md` are English. For an Apache-2.0 OSS project, the *primary extensibility guide* being non-English is an adoption blocker.
8. **Good bones worth keeping:** `no_args_is_help=True`, the friendly error→hint mapper (`main.py:137-204`), `warden scan --plan` dry-run, `warden doctor`, and Rich-based output are genuinely solid UX.

---

## 2. Installation / Distribution Today

| Channel | State | Evidence |
| :--- | :--- | :--- |
| `pip install warden-core` | Primary path; extras: `[semantic]`, `[pdf]`, `[grpc]` | `pyproject.toml:55-67` |
| GitHub Action `uses: alperduzgun/warden-core@v1` | Composite action; `pip install` on every run (no wheel cache beyond pip's); **not on Marketplace** (issue #506, roadmap G7/P0) | `action.yml:74-133` (install at 85-92, `timeout 600` scan at 133) |
| Docker | `Dockerfile` exists + `docker/` CI-sim harness; **no published image** (no ghcr/docker-hub reference anywhere) | repo root |
| pipx / uv | Works by accident (console-script entry point) but **undocumented**; no `pipx run` guidance | — |
| brew / standalone binary | None | — |
| Rust extension | Optional at build; **silent slow-fallback** when absent (`discoverer.py:141-147`); no published wheel matrix, so virtually all pip users run the slow Python discovery path while README leads with "Python/Rust engine" | roadmap G7 remainder |
| Version identity | `pyproject.toml:7` = 3.0.0 vs `docs/CHANGELOG.md` = 2.5.0 (G7, fixed in roadmap P0) | — |

### 2.1 Clean install story (spec)

**Local dev:**
```bash
pipx install warden-core          # or: uv tool install warden-core
warden init --agent
```
Requires: (a) document pipx/uv as the recommended isolated install in README §Quick Start; (b) publish a **cibuildwheel matrix** (manylinux/macos-arm64+x64/windows × cp310-cp313) that bundles `warden_core_rust` so the Rust path is what users actually get; (c) `warden doctor` gains an *install-mode* section: reports rust-ext present/absent, install channel, extras installed, and prints the exact upgrade command.

**CI / GitHub Action:**
```yaml
- uses: alperduzgun/warden-core@v1    # Marketplace-published (P0), version-pinned tags
```
Action improvements: pin the pip install to the action's own released version by default (today `pip install warden-core` floats to latest — a PR check can change behavior overnight, `action.yml:92`); add the `actions/cache` graph.db step (already specced in roadmap P2); surface `warden graph status` + scan wall-time in the step summary.

**One-off / evaluation:**
```bash
pipx run warden-core scan . --quick-start    # zero-install trial, no LLM needed
```
This works once wheels are fat (Rust bundled) and `--quick-start` is the advertised first-contact mode. Add to README above the fold.

**Post-roadmap (don't build now):** ghcr.io image publish from the existing Dockerfile (one workflow file); brew formula only if demand shows up.

---

## 3. Rules & Frames — the Extensibility Core

### 3.1 Rules: authoring format and loading (today)

- **Format:** YAML. Four rule types: `pattern` (regex), `convention`, `script` (external executable, `timeout`), `ai` (free-text LLM directive) (`docs/RULE_CREATION_GUIDE.md:64-105`). Context-aware loading via `activation: {language|framework|database}` — rule loads only when the project profile matches (`RULE_CREATION_GUIDE.md:25-60`).
- **Loading:** `RuleYamlLoader` reads `.warden/rules.yaml` (single file) and any YAML under `.warden/rules/` (`yaml_loader.py:26-27, 337-349`). Built-in defaults ship per-language in `src/warden/rules/defaults/{python,javascript}/`.
- **Schema drift:** the two guides disagree on field names — `script_path` (`RULE_CREATION_GUIDE.md:92`) vs `scriptPath` (`USER_GUIDE_PRE_POST_RULES.md` Quick Start example). One of them silently doesn't validate.
- **CLI:** `warden rules generate | refine | autoimprove` (`src/warden/cli/commands/rules.py:19,111,251`) — all three are *LLM-driven rule synthesis*. There is no `rules list`, no `rules lint` (schema validation), no `rules test`, no scaffolder.

### 3.2 Rule → phase assignment (today)

Rules attach at **two scopes only** (`USER_GUIDE_PRE_POST_RULES.md`, `RULE_CREATION_GUIDE.md:107-135`):

```yaml
global_rules: [no-secrets]              # every file, frame-independent
frame_rules:
  security:
    pre_rules:  [env-var-api-keys]      # before SecurityFrame; on_fail: stop skips the frame
    post_rules: [security-audit-script] # after SecurityFrame
    on_fail: "stop"
```

This is **frame-relative, not phase-relative**. The 11-phase pipeline (Pre-Analysis → Triage → LSP Audit → Analysis → Classification → Validation → LSP Diagnostics → Verification → Fortification → Cleaning → Baseline) exposes exactly one user-extensible region: *around frames inside the Validation phase*. A user cannot hook Triage ("force these paths to DEEP"), Verification ("apply this policy before the panel"), Fortification ("never auto-fix files matching X"), or Cleaning. Phase assignment is therefore **implicit and limited** — works, but the mental model in the docs ("assign rules to where they run") oversells what's possible.

### 3.3 Frames: authoring and discovery (today)

- **Format:** a directory with `frame.yaml` (metadata: `name/id/version/author/description`, `category`, `priority`, `scope`, `is_blocker`, `applicability`, `config_schema`, `min/max_warden_version`, `requires` — `src/warden/validation/infrastructure/frame_metadata.py:17-45`) + `frame.py` implementing `ValidationFrame` (`validation/domain/frame.py`). `config_schema` auto-generates per-frame config in `.warden/config.yaml` (`CUSTOM_FRAMES.md` §What's New).
- **Discovery (4 sources, priority-ordered):** built-in → PyPI entry points group `warden.frames` (`frame_registry.py:489`) → global `~/.warden/frames/` → project `.warden/frames/` (`frame_registry.py:512-524`) + `WARDEN_FRAME_PATHS` env. This is a genuinely good plugin architecture — better than most tools in this space.
- **Phase assignment:** none to speak of — every frame runs inside the Validation phase; ordering is by `priority` (fail-fast critical-first). That is the *right* default, but it's undocumented as a constraint, and the metadata has no `phase:` concept at all.
- **Testing:** `CUSTOM_FRAMES.md` shows hand-written pytest; `warden corpus eval --frame <id>` already works for built-in frames and is the obvious—but unadvertised—harness for custom ones (corpus files declare `corpus_labels:` expected counts).
- **UI plumbing already exists:** `FrameListItem` (`frame_registry.py:28-46`) carries source/priority/check-count for display — but no `warden frame list` command surfaces it.

### 3.4 Gap summary (the honest answer to "well-documented but clunky?")

| Area | State |
| :--- | :--- |
| Frame plugin architecture | **Good** — 4-source discovery, entry points, project-local override |
| Rule expressiveness | **Good** — 4 types incl. AI rules, activation contexts, pre/post + on_fail |
| Scaffolding | **Missing** — `warden frame create` documented but nonexistent; no `rule new`; users hand-copy YAML from two guides that contradict each other |
| Validation | **Missing** — no `lint` for rule YAML or `frame.yaml`; schema drift (`script_path`/`scriptPath`) proves nothing validates field names today |
| Test harness | **Missing as UX** — corpus-eval machinery exists but no `rule test`/`frame test` wrapper, no fixture scaffolding |
| Phase scoping | **Limited by design** — frame-relative only; no path/language scoping on assignment (only inside the rule via `activation`/`exceptions`) |
| Listing/introspection | **Missing** — no `rules list`, no `frame list` despite `FrameListItem` existing |
| Docs | **Fragmented** — 4 docs, 2 languages, 3 config locations, 1 phantom command |

---

## 4. Proposed Improvements

### 4.1 CLI ergonomics (noun-grouped, completion-enabled)

Regroup around nouns, keeping every existing invocation as a hidden deprecation alias for two minor versions:

```
warden scan | init | doctor | chat | status | version        # daily verbs stay top-level
warden graph   build|sync|status|query|enrich                # roadmap P1/P2 — already planned
warden rule    new|list|lint|test|generate|refine            # absorbs `rules` sub-app
warden frame   new|list|lint|test|install|update             # absorbs `install`, implements the phantom command
warden config  llm|show|edit                                 # unchanged
warden improve autoimprove|--report-fp ...                   # extracts the 5 --auto-improve-* flags from scan
```

Concrete fixes, smallest first:
1. Enable completion: drop `add_completion=False` (`main.py:88`).
2. Fix the `warden.yaml` error-hint to `.warden/config.yaml` (`main.py:180,186`) — it's actively misleading.
3. `warden scan` keeps ≤15 core flags; `--auto-improve-*` moves to `warden improve` (alias preserved); flag help groups via Typer rich panels ("Scan scope", "Output", "CI").
4. One config truth: `.warden/config.yaml` is canonical; `rules.yaml`/`rules/` stay as *rule content* locations but get documented as exactly two (file or dir), and `root.yaml` references are corrected in docs.
5. Translate `RULE_CREATION_GUIDE.md` to English (keep TR as `.tr.md` if desired); reconcile `script_path` vs `scriptPath` (accept both in the loader, document snake_case).

### 4.2 Install/distribution

Priority order: (1) **wheel matrix with bundled Rust ext** (cibuildwheel; closes the G7 remainder and makes the README's performance story true for pip users), (2) **Action version-pinning** (`action.yml:92` installs floating latest — pin to the action's release tag), (3) **pipx/uv documentation** + `pipx run warden-core scan . --quick-start` as the advertised trial path, (4) `warden doctor` install-mode report, (5) ghcr image (post-roadmap).

### 4.3 Rules & frames authoring DX (the core ask)

**Scaffolding (new, thin — each is a template-writer, ~a day each):**

```bash
warden rule new no-print --type pattern --language python --frame security --pre
# → writes .warden/rules/no-print.yaml with valid schema, pattern stub,
#   activation block, and the frame_rules attachment — in ONE step
#   (today: hand-edit two files per two contradictory guides)

warden frame new redis-security [--priority high] [--project|--global]
# → implements the documented-but-missing command (CUSTOM_FRAMES.md Quick Start):
#   frame.yaml (schema-valid, config_schema stub), frame.py (ValidationFrame subclass
#   with execute_async skeleton), tests/test_frame.py, corpus/redis_tp.py with corpus_labels
```

**Validation (`lint`) — Pydantic models already exist for rules (`ProjectRuleConfig`) and frames (`FrameMetadata.validate`); expose them:**

```bash
warden rule lint              # all rule YAML: schema, unknown fields (catches scriptPath drift),
                              # regex compile check, dangling frame_rules references
warden frame lint <id>        # frame.yaml schema + frame.py imports + version-range sanity
```

**Test harness — wrap what exists instead of building new:**

```bash
warden rule test no-print --fixture examples/bad.py     # runs ONLY this rule, shows match spans
warden frame test redis-security                        # = corpus eval scoped to the frame's corpus/
                                                        # dir; reuses corpus_labels F1 machinery
```

`warden corpus eval --frame` already computes F1 against labeled fixtures — `frame test` is a UX alias plus auto-discovery of the frame's own `corpus/` directory (which `frame new` scaffolds). This gives custom-frame authors the *same* quality gate the core team uses.

**Phase assignment — make the model explicit, then extend it conservatively:**

1. *Document reality first:* frames run in Validation, ordered by priority; rules attach globally or frame-relative (pre/post). This sentence is missing from every guide.
2. *Add assignment-scoping* (cheap, schema-only): `frame_rules.<frame>.pre_rules` entries become either a string (today) or `{id, paths: ["src/api/**"], languages: [python]}` — scoping at the *attachment*, not only inside the rule.
3. *Post-MVP — phase hooks for deterministic rules:* a `phase:` field on rules, valid values limited to phases with a safe, defined contract:
   ```yaml
   - id: force-deep-payment
     type: pattern
     phase: triage            # contract: may raise a file's triage tier, never lower it
     pattern: "payments/"
     action: { tier: deep }
   - id: never-autofix-migrations
     phase: fortification     # contract: may veto a fix, never author one
     paths: ["migrations/**"]
     action: veto
   ```
   Each opened phase gets a one-line contract (Triage: tier-raise only; Verification: evidence-inject/veto; Fortification: veto; Cleaning: exclude). AI-type rules stay out of phase hooks (cost containment — they remain frame-scoped). This is deliberately *not* a general plugin bus; it's four narrow, auditable extension points.

### 4.4 The graph/intent tie-in (the force multiplier)

Once roadmap P1 lands, user rules and frames should query the graph instead of regexing blind:

1. **`GraphAware` mixin for custom frames** — exact precedent: `TaintAware` (`src/warden/validation/domain/mixins.py`, advertised in README:214-228). A frame declares the mixin and receives a read-only `GraphStore` handle + intent accessor:
   ```python
   class RedisSecurityFrame(ValidationFrame, GraphAware):
       async def execute_async(self, code_file):
           callers = self.graph.callers(fqn)          # SQL-backed, <50ms
           role = self.intent.role_of(code_file.path) # Layer-A role
   ```
2. **New rule type `graph`** — declarative graph predicates, zero Python:
   ```yaml
   - id: orphan-public-service
     type: graph
     query: who_uses                 # who_uses | callers | impact | intent_role
     target: "{symbol}"              # bound per public symbol in matched files
     condition: { count: 0 }        # fires when nobody calls it
     activation: { language: python }
     message: "Public service class has no non-test callers"
   ```
   Evaluated against the SQLite store during the Validation phase — deterministic, fast, and impossible to express as regex.
3. **AI rules get graph evidence injection** — the existing `GraphQueryService.format_as_prompt()` (`graph_query_service.py:65-76`) is reused so an `ai` rule's prompt automatically carries callers/role/change-history for the file under review. Roadmap P3 already extends this service for the VerifierPanel; rules ride the same extension.

This is the payoff alignment: the engine roadmap builds the queryable brain; this layer hands users the query language.

---

## 5. Roadmap Integration (no MVP bloat)

| Item | Lands | Rationale |
| :--- | :--- | :--- |
| Version alignment, Marketplace publish | **P0 (already in roadmap)** | unchanged |
| Fix `warden.yaml` hint, enable completion, doc-language fix, `script_path` reconcile | **P0-adjacent hygiene** (hours, zero risk — can ride the P0 PR) | trivially small; fixing actively-wrong output is stop-the-bleeding by another name |
| Action version-pinning | **P2** (Action is being edited for graph cache anyway) | one line in the same file |
| `warden graph` CLI | **P1/P2 (already in roadmap)** | unchanged |
| `GraphAware` mixin | **P1 tail** (~1 day; read-only facade over the GraphStore ABC being built anyway) | cheapest possible tie-in, unblocks community experimentation early |
| Wheel matrix (Rust bundled) | **parallel to P1-P3, owned by packaging** — engineering-independent of the engine critical path | G7 remainder; explicitly tracked, not silently deferred again |
| `rule new` / `frame new` / `rule lint` / `frame lint` / `list` | **P6 (polish phase) — rename P6 to "Polish + DX"** (~+3-4 days on P6's 1-1.5 wks) | scaffolders are template-writers over existing schemas; the phantom `frame create` doc bug makes `frame new` the highest-priority item in the batch |
| `rule test` / `frame test` harness | **P6** | UX wrappers over existing corpus-eval machinery |
| Graph rule type (`type: graph`) | **P6, after P1** (needs stable GraphStore queries) | declarative façade over canned SQL |
| Phase hooks (`phase:` on rules), `warden improve` extraction, attachment-scoping | **post-roadmap** (design ratified here, build after MVP proves the panel + graph) | real new semantics in the pipeline runner; must not compete with P3's pipeline changes for review attention |
| ghcr image, brew | **post-roadmap, demand-driven** | — |

**MVP discipline check:** nothing above adds engineering to P0-P3 except items measured in hours (hint fix, completion flag, doc corrections) that ride existing PRs. The substantive DX build (scaffolders, harnesses, graph rule type) is a P6 enlargement of ~half a week, plus one packaging track that runs off the critical path entirely.

---

## Appendix: Evidence Index

`main.py:88` (completion off) · `main.py:93-118` (registry) · `main.py:180-186` (wrong config hint) · `scan.py:360-402` (30 flags; auto-improve cluster 397-401) · `pyproject.toml:55-67,83-84` (extras, entry point) · `action.yml:85-92,133` (floating pip install, timeout) · `discoverer.py:141-147` (Rust silent fallback) · `yaml_loader.py:26-27,337-349` (rule locations) · `rules.py:19,111,251` (rules CLI = generate/refine/autoimprove only) · `frame_registry.py:489,512-524` (entry points `warden.frames`, dual frame dirs) · `frame_metadata.py:17-45` (frame.yaml schema) · `frame_registry.py:28-46` (`FrameListItem`, unused by any CLI) · `RULE_CREATION_GUIDE.md:64-135` (rule types, assignment; Turkish; `script_path` at :92) · `USER_GUIDE_PRE_POST_RULES.md` Quick Start (`scriptPath`, `.warden/rules.yaml`) · `CUSTOM_FRAMES.md` Quick Start (phantom `warden frame create`) · `COMMAND_SYSTEM.md:1-145` (chat TUI command surface) · `validation/domain/mixins.py` (`TaintAware` precedent) · `graph_query_service.py:65-76` (prompt evidence formatter)
