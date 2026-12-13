### AMBATRON (folder 39_SatriaRidhoRamadana__GeoTron)
Type: git   Parts: backend (Express 5 + node:sqlite), frontend (React 19 + Vite + Cesium), 3d-visualization (React/TS prototype)   Stack: node   Commit: 2f23bce 2026-12-13 22:32:56 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I9,I13,I16,I17 | P3,P4,P5,P7 | 4 | I1 frontend/.env:5 committed Cesium Ion JWT (gitleaks jwt, real); I9 no dependency scan in any doc; I13 frontend/src/services/events.js:62,92 + spatial.js:39,73 `.catch(() => {})`; I16 backend/src/services/wrappedEngine.js 1219 scc code lines = 25.8% of 4717 JS lines; I17 data/geotron.sqlite runtime cache DB committed; P3 eventService.js:14-27,162-174 + routes/spatial.js:5-10 + wrappedEngine.js:28-40; P4 middleware/errors.js:5-17 registered app.js:41; P5 backend/tests: 13 cases, 91 asserts on own code; P7 app.js:17 /api/health |

M = 5, P = 4. Score = 5 + 4 - 5 = **4**.

Not mistakes (checked): .env.example in backend and frontend (I2); admin sync guarded by Bearer ADMIN_TOKEN (I3); no uploads (I4 N/A); thorough query validation (I5); HTTPS app URL (I6); frontend only calls own backend (I7); osv 0 hits across 3 lockfiles (I8); semgrep 0 findings (I10); MAGMA calls have AbortSignal.timeout, error mapping, shape checks, stale-cache fallback (I11, I12, I14); routes/services/models layering (I15); env-overridable config (I18); lockfiles in all parts (I19); scripts resolve (I20).

Unlisted (no points): committed frontend/.env also sets an http:// backend URL; frontend fetch has no timeout; admin token compared with `!==`; CORS permissive when CORS_ORIGIN unset; no root README, frontend README is the Vite template; gitignored Postman collection committed anyway; 3d-visualization is a separate, unwired prototype.

Flags: CRITICAL-SECURITY (Cesium Ion token committed in frontend/.env:5), PROPRIETARY (Cesium Ion, CesiumMap.jsx:65; no alternative/approval documented)
Strength: Well-layered backend with careful MAGMA client (token reuse on disk, outbound rate limit, 429 Retry-After, timeouts, stale-cache fallback) and real fixture-based tests.
Weakness: Committed client .env with a real Cesium token, silent `.catch(() => {})` in frontend services, one 1.2k-line engine file, no dependency scan or CI.
Confidence: medium (I17 on a 20 KB runtime cache DB and I16 at 25.8% are borderline; juror may override)
Not verified: whether the Cesium Ion token is still active or domain-restricted; git history (shallow clone); runtime behaviour.


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 4 -> 6.** Mistakes now: I9,I16,I17. Practices now: P3,P4,P5,P7. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: no deploy config (no railway/vercel/render/netlify/fly/Procfile/Dockerfile/compose; READMEs give no deploy steps). Wired runnable parts: backend (backend/package.json start: node src/server.js) serving frontend (frontend/src/services/apiClient.js:12 VITE_API_BASE_URL -> own backend). 3d-visualization is an unwired prototype. Runtime practices judged on backend.

- I1: yes -> no (changed). Only gitleaks hit: frontend/.env:5 VITE_CESIUM_ION_TOKEN (jwt, eyJh...) = Cesium Ion browser-side access token, public by design (shipped to the browser via VITE_ prefix) -> excluded by final rule. backend/.env.example has empty MAGMA_APP_ID/SECRET/ADMIN_TOKEN; Postman collection uses {{app-id}}/{{app-secret}}/{{token}} placeholders; no hard-coded password/secret in backend/src, frontend/src, 3d-visualization/src; no demo email/password in any README/docs; data/geotron.sqlite holds schema only.
- I13: yes -> no (changed). frontend/src/services/events.js:62,92 and spatial.js:39,73 swallow only best-effort IndexedDB cache writes after a successful fetch (response still returned at :64/:94/:41/:75); offline fallbacks (events.js:66-83, spatial.js:43-47,77-81) are labelled meta.cache 'offline'/source 'MAGMA (Penyimpanan Offline)' and otherwise re-throw; events.js:70 getLastSyncTime().catch(()=>null) only affects a timestamp within an offline-labelled response; ConnectionBadge.jsx:16 swallows a sync-indicator status poll (UI badge only); offlineModule.js:751-753 status summary for the offline page; MapPanel.jsx:96 exitFullscreen; sw.js:108 cache.put. Backend catches all re-throw AppError (magmaService.js:52,81,92,156), mark stale with markCacheError (eventService.js:54-57, wrappedCollector.js:43-46,374-377), or record error in meta (wrappedCollector.js:87-88,150-160; syncService.js:25-26).
- P1: no -> no (same). backend/src/app.js:10-44 registers no inbound rate limiter; no rate-limit dependency in backend/package.json; magmaService.js:16,73 throttles outbound MAGMA calls only (does not count).
- P2: no -> no (same). backend/src/app.js:13 only app.disable('x-powered-by'); no helmet/setHeader/CSP/CSRF in backend/src; no deploy config with headers.
- P4: yes -> yes (same). backend/src/middleware/errors.js:5-17 central errorHandler returning consistent {error:{code,message}} with console.error logging at :15; registered backend/src/app.js:41 after 404 handler (:38-40); routes wrapped with asyncHandler (utils/errors.js:11-13). Backend is the wired API part (no deploy config).
