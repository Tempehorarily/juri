### K Boy (folder 42_drive)
Type: zip (Drive)   Parts: backend (FastAPI) + frontend (React/Vite PWA) + Telegram bot   Stack: Python 3.12 / FastAPI / SQLite, TypeScript / React 19 / MapLibre   Commit: drive/zip
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I14,I18 | P1,P2,P3,P4,P5,P7 | 7 (5 + 5 - 3) | I13: backend/telegram_bot.py:358-359 `except sqlite3.Error: pass`; backend/app/routes/wms.py:316-317 MagmaError -> 204 with no log; frontend/src/pages/Beranda.tsx:85, DataBencana.tsx:28,33 `.catch(() => {})`. I14: backend/magma_api.py:77,80 login response `data["expired_at"]`/`data["token"]` with no shape check; telegram_bot.py:315 `completion["choices"][0]["message"]["content"]`. I18: backend/magma_api.py:16 MAGMA base URL hard-coded in the active worker client (config.py:17 `magma_url` is ignored there). P1: app/routes/deps.py:27-60 per-IP limiter on all general routes. P2: app/main.py:28-35,79-90 security headers middleware. P3: pydantic models with bounds (account.py:42-84, data.py:24-27, factcheck.py:380, answer.py:447). P4: main.py:92-95 global handler + logging_setup.py. P5: 2 test files, 7 test cases, 26 assertions on own code. P7: data.py:237 /api/health. |

Flags: PROPRIETARY (Esri ArcGIS basemap tiles in Peta.tsx:16-18, Exa search API and NaraRouter LLM in telegram_bot.py:42-43, Telegram Bot API; record only), NO-HISTORY (Drive zip)
Strength: Careful backend. The MAGMA token is reused, logins are capped, quota is tracked, and timeouts are set everywhere. Pydantic validation, per-IP rate limits, security headers and a global error handler are wired in, and there are real offline tests.
Weakness: Two parallel MAGMA clients (the active one has a hard-coded base URL), some errors are silently swallowed in the frontend data loads and the WMS proxy, and there is no CI.
Confidence: medium (I14 is a judgement call. The direct indexing is caught by broad except clauses upstream, but the response shape is never checked.)
Not verified: runtime behaviour, the deployed app, and history (zip). ManualBook PDF and demo video not read (not needed: I9 is settled by docs/AUDIT.md). UNLISTED: unused deps (pywebpush, python-telegram-bot, apscheduler), likely dead app/ingest/jobs code, inline SQL in data.py routes, an in-memory rate limiter, and a Caddyfile CSP that omits the Esri tile hosts.
