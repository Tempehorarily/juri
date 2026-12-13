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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 7 -> 7.** Mistakes now: I13,I14,I18. Practices now: P1,P2,P3,P4,P5,P7. Flags: PROPRIETARY;NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Backend FastAPI (cekmagma-main/backend, app.main:app) behind Caddy on a VPS: deploy/deploy.sh:20-30 installs deploy/systemd/siaga-api.service (ExecStart uvicorn app.main:app on 127.0.0.1:8000) and copies deploy/Caddyfile (handle /api/* reverse_proxy 127.0.0.1:8000; static frontend/dist). Worker (app.ingest.scheduler) and bot are separate services. Caddyfile host is a placeholder (siaga.example.id) to be replaced by the team domain.

- I1: no -> no (same). reports/tool_output/42_drive/gitleaks.json = []; .env.example values empty (incl. PVMBG_ADMIN_CODE=); grep of README/REFERENSI/py/ts/tsx for password/login/demo found no hard-coded credential or demo login; Manual Book CekMagma.docx text only describes the login/register flow, no credentials; Akun.tsx:110-111 sends user-typed values only
- I13: yes -> yes (same). frontend/src/pages/DataBencana.tsx:28 `.catch(() => {})` on Promise.all([api.volcanoes(), api.mapOverview()]) with no error state (api.ts req throws ApiError on !res.ok, which is discarded); on failure volcanoes/events stay [] and the user sees 'Daftar Gunung Api (0)' at DataBencana.tsx:65 and 'Belum ada laporan gerakan tanah tersimpan' / 'Belum ada kajian gempa tersimpan' at DataBencana.tsx:88 and :112 as if real. Same pattern at Beranda.tsx:85 (mapOverview failure leaves the map empty). Not counted: wms.py:70-71 (tile 204 fallback for map overlay, commented), telegram_bot.py:358-360 (bot settings read falls back to default config, not data shown as real), DataBencana.tsx:33 (detail click does nothing; no fake data shown), Pengingat.tsx/api.ts localStorage catches (best-effort).
- P1: yes -> yes (same). backend/app/routes/deps.py:33-60 per-IP sliding-window limiter raising 429; applied via dependencies=[Depends(rate(...))] to general API routes of the deployed API: data.py:30,35,43,88,160,212,228; wms.py:52,96; factcheck.py:29,62; answer.py:65,79; account.py:140,171. Not login-only.
- P2: yes -> yes (same). backend/app/main.py:28-35 SECURITY_HEADERS (nosniff, X-Frame-Options DENY, Referrer-Policy, Permissions-Policy, COOP, CSP) set on every response by middleware main.py:79-90 in the deployed API; additionally deploy/Caddyfile:6-15 header block, installed by deploy/deploy.sh:29-30
- P4: yes -> yes (same). backend/app/main.py:92-95 global @app.exception_handler(Exception) with log.exception and uniform JSON 500; logging configured by app/logging_setup.py:16-22 (basicConfig + redaction filter), called at main.py:47 in lifespan


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. sourcecode-siagalapis_extracted/cekmagma-main/frontend/src/pages/Beranda.tsx has 854 code lines and TypeScript is 46% of own code, so I16 = yes. **Nilai Implementasi: 7 -> 6.**
