### The Blackest Anomaly V2 (folder 28_Aryadph__SEGARANAV)
Type: git   Parts: backend (FastAPI) / frontend (static Leaflet JS) / mobile (.NET MAUI WebView wrapper)   Stack: Python, vanilla JS, C#   Commit: 593eb57 2026-12-13 14:23 +0000 (shallow)
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I5,I8,I10,I12,I13,I15,I17,I18 | P3,P7 | 1 (5+2-8 = -1, clamped) | I5 backend/main.py:362 `corridors: list[dict]` used unchecked at geo_engine.py:163-167, radii unbounded; I8 osv starlette 0.41.3 HIGH x3, anyio 4.9.0 + certifi CRITICAL (transitive runtime); I10 main.py:22,54-55 CORS default `*` + allow_credentials, no ALLOWED_ORIGINS in vercel.json/.env.example; I12 frontend/script.js:324,414,415 fetch without timeout; I13 main.py:83-84, 98-99 `except Exception: pass`; I15 frontend/script.js mixes fetch, geofence logic (519-678) and DOM; I17 .vscode/ committed; I18 script.js:1 hard-coded backend URL, SegaraNavMaui.csproj:5-6 `E:\AndroidSDK`. P3 main.py:354-367 pydantic model + Query bounds (309); P7 main.py:206-215 /api/health |

Flags: NO-HISTORY; DISQUALIFY-REVIEW (main.py:32-42,135 spoofed Chrome UA + Origin/Referer magma.esdm.go.id on MAGMA calls, comments about F5 WAF blocking cloud IPs: possible WAF evasion, committee decides); MOCK-DATA (script.js:4-283 default levels/ash vectors shown as observed in script.js:772-775 when backend and cache fail, no on-screen label)
Unlisted: frontend expects `json.routes` from /routes/overpass but backend returns the raw Overpass payload (OSM corridors never shown); runtime write of magma_snapshot.json on read-only Vercel FS; MAGMA credentials sent as GET query params on login; login error echoes MAGMA response body; snapshot fallback has no staleness marker; .env.example var name (MAGMA_API_URL) does not match code (MAGMA_BASE_URL); frontend duplicated into mobile wwwroot.
Strength: Backend keeps MAGMA credentials server-side with a locked 1-hour token cache, 401 refresh, timeouts on every httpx call and a snapshot fallback; geofencing split into geo_engine.py.
Weakness: No tests, CI, logging or error handler; wildcard CORS with credentials; silent excepts; vulnerable transitive deps; the frontend is one monolithic script with a hard-coded backend URL.
Confidence: medium (I5, I12, I15 are judgment calls; without them the score is 2)   Not verified: MAGMA login endpoint/base URL vs official docs; actual Vercel env (ALLOWED_ORIGINS); git history (shallow); per-file scc code lines (I16 estimated by hand at ~777 logic lines after excluding data tables).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 1 -> 1.** Mistakes now: I5,I8,I10,I12,I13,I15,I17,I18. Practices now: P3,P7. Flags: NO-HISTORY;DISQUALIFY-REVIEW;MOCK-DATA. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: API: backend/ on Vercel (backend/vercel.json:5-6 builds main.py with @vercel/python, all routes -> main.py; frontend/script.js:1 calls segaranav-api.vercel.app). UI: static frontend/ on GitHub Pages (root index.html:5 meta refresh to ./frontend/; APP_URL aryadph.github.io/SEGARANAV/). Runtime practices judged on backend/main.py; static frontend has no server code.

- I1: no -> no (same). gitleaks.json = [] (0 hits); .env.example:2-3 and README.md:128 placeholders (masukkan_..._panitia); backend/main.py:17-18 creds from env only; no password/login in frontend/*.js, mobile/*.cs or README (grep for password/login/secret read)
- I13: yes -> yes (same). backend/main.py:189 'except HTTPException' in fetch_magma_v2 -> main.py:190-192 returns the committed stale magma_snapshot.json payload with no log, no source/staleness marker; reaches client via GET /volcanoes/status main.py:229, and frontend/script.js:438 labels it 'Live MAGMA API' (snapshot has no updated_at) and script.js:475/480 render the snapshot level as live data. Other sites not I13: main.py:83 (snapshot read fail -> None -> original error re-raised at main.py:199), main.py:98 (best-effort snapshot write), offline_guard.js:54 (audio unlock), mobile/MainPage.xaml.cs:35 (permission request, UI), script.js:350/494 log via console.info
- P1: no -> no (same). backend/main.py has no rate limiting (no slowapi/limiter/middleware other than CORS at main.py:52-58); backend/vercel.json has no limits
- P2: no -> no (same). backend/main.py only CORSMiddleware (main.py:52-58, wildcard); no security headers or CSRF; backend/vercel.json has no headers block; GitHub Pages frontend has no CSP meta (index.html only meta refresh)
- P4: no -> no (same). backend/main.py: no logging/logger import, no @app.exception_handler or error middleware; errors are per-route HTTPException only


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. frontend/script.js has 1073 code lines and JavaScript is 80% of own code, so I16 = yes. **Nilai Implementasi: 1 -> 1.**


## I12 strict re-audit (14 Dec 2026)
I12 changed yes -> no: External calls are only in backend/main.py: httpx.AsyncClient(timeout=20.0) at 135, (timeout=25.0) at 171, Overpass (timeout=18.0) at 339. Browser/mobile-webview fetches frontend/script.js:324,414,415 (and identical mobile/Resources/Raw/wwwroot/script.js) go to the team's own backend API_BASE_URL (script.js:1, segaranav-api on Vercel). MAUI C# code has no HttpClient calls.
**Nilai Implementasi: 1 -> 1.**
