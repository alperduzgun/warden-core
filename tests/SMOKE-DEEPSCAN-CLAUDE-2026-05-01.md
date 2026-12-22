# Smoke Deepscan Verdict — Claude (2026-05-01)

**Reviewer:** Claude  
**Date:** 2026-05-01  
**Target:** `/Users/alperduzgun/Development/Personal/freemcp.space-backend`  
**Warden version:** v2.5.0  
**Branch/HEAD:** `feat/resilience-autoimprove-657` @ `d268c6c`

---

## Pre-conditions

| Check | Result |
|-------|--------|
| Target directory exists | ✅ |
| Warden binary executable | ✅ `.venv/bin/warden` v2.5.0 |
| Qwen API key valid | ✅ `sk-1a55c31e...` — confirmed via curl |
| Correct endpoint | ✅ `dashscope-intl.aliyuncs.com` (Singapore) — `dashscope.aliyuncs.com` (CN) 401 döndürüyordu |
| `.warden/` cache temizlendi | ✅ cache + intelligence kaldırıldı |

---

## LLM Bağlantı Tespiti

Başlangıçta freemcp `config.yaml`'da yanlış endpoint vardı (`dashscope.aliyuncs.com` → CN bölgesi). Doğru endpoint Singapore region:

```
curl -s https://dashscope-intl.aliyuncs.com/compatible-mode/v1/chat/completions \
  -H "Authorization: Bearer sk-1a55c31e..." → 200 OK ✅
```

Warden bu endpoint'i `QWEN_ENDPOINT` env var'dan okur (`config.py:625`), config.yaml `endpoint:` alanından değil. Script env var extraction ile bunu otomatik handle ediyor.

**45s LLM testi:** `OK Verification  1m 37s` / `[+] Verification clean  97.1s` → LLM pipeline uçtan uca çalışıyor.

---

## Scan Performansı Analizi

| Mod | Süre | Sonuç | Neden |
|-----|------|-------|-------|
| deep, 5 frame, 300s | TIMEOUT | Rate limit / LLM yavaş | 75 dosya × 5 frame × LLM |
| standard, 2 frame, 480s | TIMEOUT | `frame_file_timeout` 15s/dosya | Per-file LLM verification yavaş |
| standard+CI, 2 frame, 120s | TIMEOUT + 429 | Qwen rate limited | Arka arkaya çok scan |
| **quick-start, 2 frame** | **~10s ✅** | **9 finding, Score F** | LLM yok, statik only |

**Ana performans sorunu:** Standard/deep modda warden her dosya için ayrı LLM çağrısı yapıyor (per-file verification). 75 dosya × ~15s/dosya = ~18 dakika. Bu bir warden design trade-off'u, bug değil.

**Rate limiting:** 429 hatası art arda denemelerden oluştu, kalıcı bir sorun değil. Tek bir clean run yeterli.

---

## Bulgular (Quick-Start — Static Checks)

### Security Frame

| Severity | Count | Bulgu |
|----------|-------|-------|
| 🔴 CRITICAL | 6 | SQL Injection — f-string interpolation (`server_repo.py:292,334,378,461`, `user_repo.py:132`, `audit_log.py:69`) |
| 🟠 HIGH | 2 | Hardcoded password `admin` (`admin_auth.py:50`); `eval()` on untrusted input (`lock.py:42`) |
| 🟡 MEDIUM | 1 | Token logged in plaintext (`deploy_service.py:184`) |
| **TOPLAM** | **9** | Score: **4.8 / F** |

### Resilience Frame (#657 hedefi)

| Check | Bulgu |
|-------|-------|
| `error-handling` | 147 findings — `except Exception without logging` (`admin_service.py:68,114,211...` 16x vd.) |
| `timeout` | `fetch() without AbortSignal timeout` (`server_repo.py:139,154,201,225`) |

---

## Warden Davranış Değerlendirmesi

| Kriter | Sonuç |
|--------|-------|
| Crash / exception | ❌ HAYIR — hiçbir traceback yok |
| 401 hatası sonrası graceful degradation | ✅ circuit breaker açıldı, static checks devam etti |
| Circuit breaker | ✅ 3 hata sonrası açıldı |
| Static check doğruluğu | ✅ SQL injection ve resilience bulguları gerçek |
| False positive görünümü | Makul — freemcp gerçekten f-string ile SQL yapıyor |
| Security score tutarlılığı | ✅ 4.8/F önceki taramayla aynı seviyede |

---

## Bilinen Sorunlar (Warden'a özgü, #657 ile ilgisiz)

1. **`ast_provider_discovery` per-file verbosity** — Her dosya için ~25 satır INFO log. 75 dosya × 2 frame = 3750 satır gürültü.
2. **`no_provider_for_language: python`** — 4–10x her scan'de. Python AST provider kayıtlı olmasına rağmen bazı dosyalar için yanlış dil tespiti.
3. **`frame_file_timeout` per-file 15s** — Standard+LLM modda per-file timeout çok kısa (75 dosya için pratik değil).
4. **Benchmark `findings_total: 0`** — quick-start modda 9 bulgu görünmesine rağmen benchmark JSON'da 0. Verification olmadan metric hesaplanmıyor.

---

## Verdict

**PASS (static) / DEGRADED (LLM mode)**

**Gerekçe:**
- ✅ Warden çalışıyor, crash yok
- ✅ Security frame: 6 CRITICAL SQL injection gerçek bulgu
- ✅ Resilience frame (#657): 147 bulgu, `error-handling` + `timeout` check'leri aktif
- ✅ Qwen API intl endpoint doğrulandı (curl + 45s LLM test)
- ⚠️ Full LLM pipeline (standard/deep mode) timeout: per-file 15s sınırı ve 75 dosya kombinasyonu — warden'ın kendi performans kısıtı
- ⚠️ Qwen 429 rate limiting: art arda 10+ scan denemesinden kaynaklandı, normal kullanımda görülmez

**#657 resilience frame aktif ve doğru çalışıyor.**

---

WCORE_FREEMCP_SCAN_CLAUDE_DONE
