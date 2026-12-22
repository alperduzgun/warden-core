# Warden Flow — Quick Reference (Personal Notes, gitignored)

> **Kaynak:** `tests/FLOW-CONSENSUS-2026-04-28.md` (660 satır, R1+R2+R3 dual clash, Claude+Kimi imzalı)
> **Detaylı versiyon:** `.notes/WARDEN-FLOW-FULL.md`
> **Tarih:** 2026-04-28

---

## Tek Cümle Özet
Warden = **Rust ile dosya bul → 13 frame ile tara → LLM ile bulguları doğrula + düzeltme öner → SARIF/PR yorumu/cache çıkar**, üstüne kendi kendini geliştirir + corpus ile F1 skoruyla kaliteyi ölçer.

---

## `warden scan <klasör>` Çalışınca:

### 1️⃣ Dosya Keşfi (Discovery)
- Rust motoru → klasördeki dosyaları bulur
- `.gitignore` + `.wardenignore` dinler
- Paralel hash (sha2), line count, binary check
- Ana dosya: `src/warden/analysis/application/discovery/discoverer.py:155`

### 2️⃣ Pipeline (11 Faz)
**Orchestrator:** `src/warden/pipeline/application/orchestrator/orchestrator.py:38`

| # | Faz | Ne Yapar | LLM? |
|---|-----|----------|------|
| 0 | Pre-Analysis | AST cache + taint + code graph | ❌ |
| 0.5 | **Triage** | Dosya başına FAST/MIDDLE/DEEP | bazen |
| 0.8 | LSP Audit | Tip kontrolü chain validation | ❌ |
| 1 | Analysis | Kalite metrikleri, hotspot | bazen |
| 2 | Classification | Hangi frame seçilsin | bazen |
| 3 | **Validation** | **13 frame** + bulgular | frame başına |
| 3.3 | LSP Diagnostics | Tip hataları → bulgu | ❌ |
| 3.5 | **Verification** | LLM bulguyu onaylar (FP filtre) | ✅ |
| 4 | Fortification | LLM düzeltme önerisi | ✅ |
| 5 | Cleaning | LLM kod temizleme | ✅ |
| POST | Baseline | Bilinen bug'ları sustur | ❌ |

**CI Mode:** Fortification + Cleaning + Verification kapatılır (`pipeline_phase_runner.py:173-196`).

### 3️⃣ 13 Validation Frame
`src/warden/validation/frames/`
- **9 normal:** `security`, `antipattern`, `architecture`, `orphan`, `resilience`, `fuzz`, `property`, `gitchanges`, `spec`
- **4 Contract Mode only:** `async_race`, `dead_data`, `protocol_breach`, `stale_sync`
- **SecurityFrame içinde 14 ayrı güvenlik check'i**

### 4️⃣ LLM Provider'lar
- **13 provider:** Ollama, Qwen, Claude, GPT, Cohere, vs.
- **Default:** `qwen-coder-turbo`
- **Self-healing:** Ollama yoksa otomatik model çeker (ModelHealer, Ollama auto-pull)
- **Promptlar:** `.md` dosyaları, path-traversal korumalı

### 5️⃣ Çıktılar
- Terminal raporu (Rich TUI)
- SARIF (GitHub kod tarama)
- Badge SVG (`warden_badge.svg`)
- `.warden/cache/` cross-run cache
- `action.yml` GitHub Action: SARIF upload + PR yorumu + diff-mode

### 6️⃣ Akıllı Özellikler
- **`--auto-improve`** (#648): rules + resilience kuralları kendini geliştirir, FP azaltır
- **`--report-fp`**: kullanıcı yanlış bulguyu rapor eder, sistem öğrenir
- **Corpus eval** (`verify/corpus/`): F1 skorlaması, `--min-f1 0.90` CI gate
- **Self-scan**: Warden kendi kodunu da tarar
- **Contract Mode**: ekstra 4 frame ile sıkı denetim

---

## CLI Komutları

| Komut | Amaç |
|-------|------|
| `warden init` | İlk kurulum, `.warden/` oluştur |
| `warden scan <path>` | Ana tarama (en sık kullanım) |
| `warden chat` | Node.js TUI sohbet (npm start:raw) |
| `warden config llm edit` | Rich TUI provider yapılandırma |
| `warden serve {ipc,grpc,mcp}` | Backend hizmet başlat |
| `warden corpus` | Corpus eval CLI |
| `warden rules` | Rules autoimprove CLI |

---

## Stack
- **Python 3.10+** + **Rust PyO3 extension** (`warden_core_rust`)
- Typer (CLI), Rich + Textual (TUI), tree-sitter (7 dil), Pydantic v2
- Apache-2.0, Beta status
- Repo: `git@github.com:alperduzgun/warden-core.git`

---

## Anlaşılırlık Skoru: 9/10
*(Consensus'a göre — `tests/FLOW-CONSENSUS-2026-04-28.md` §16)*

## R2'de Düzeltilen R1 Hataları
- Security check sayısı: ~~15~~ → **14**
- Provider sayısı: **13** (R1'lerde belirtilmemiş)
- ModelHealer: ~~"Pydantic healing"~~ → **Ollama auto-pull**
- Autoimprove corpus: ~~`.warden/corpus/`~~ → **`verify/corpus/`**
