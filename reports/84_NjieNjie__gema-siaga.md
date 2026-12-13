### last game (folder 84_NjieNjie__gema-siaga)
Type: git   Parts: Cloudflare Worker (live) + Express server (alt. deploy) + Vite client   Stack: Node.js (vanilla JS, Express 5, Leaflet)   Commit: 6149160 2026-12-13 23:45:03 +0700
Aspect: Implementasi (row 84, live row 83)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16,I18 | P2,P3,P4,P5,P7 | 7 | see below |

Mistakes
- I13: worker/magmaKvGateway.js:506 `.catch(() => ({ data: { data: [] } }))` on the MAGMA ground-movement fetch (also 504-505 and 507-508 for VEN, VONA, press releases and CAP) drops the error with no log. The snapshot is still labelled `mode: 'live'` (386-398) and reaches the user as "Tidak ada laporan gerakan tanah pada filter ini." (client/src/main.js:1370 -> 1461).
- I16: client/src/main.js has 1892 lines (about 1734 code lines). JavaScript is about 70% of the team's code lines.
- I18: server/constants.js:1 hard-codes the MAGMA base URL with no env override. Used in worker/magmaKvGateway.js:172,302,609 and server/magmaClient.js:176,330,710.

Practices (the live part is the Cloudflare Worker, deployed with scripts/build-cf-output.mjs / `npm run build:cf`; APP_URL is on workers.dev)
- P2: worker/index.js:49-69 sets security headers (CSP, XFO, nosniff, HSTS and others). They are applied to every API response (111-121) and every asset response (123-133, 190). A same-origin CSRF check covers every POST.
- P3: the server/sanitizer.js validators (coordinates bbox, dates, page 1..100, WMS whitelist) are used in worker/index.js:485-494, 552, 627-649. validateChatPayload is used at 440.
- P4: a central try/catch, worker/index.js:679-691, logs structured JSON and gives a consistent error body. logStructured is in magmaKvGateway.js:42-49. Observability logs are enabled in build-cf-output.mjs:51-63.
- P5: 8 test files with 35 test cases and about 199 assertions against the team's own modules.
- P7: GET /api/health in worker/index.js:234.
- P1 is a no. The worker limits only /api/chat (137-179). The general /api limiter is only in the Express server (server/app.js:167-193), which does not run the live app.
- P6 is a no: there is no CI and no lint config.

Flags: PROPRIETARY (Cloudflare Workers/KV/Workers AI, Google Sign-In, Esri World Imagery basemap, optional OpenRouter)
UNLISTED: the chat route (worker/index.js:443-452) swallows gateway errors and uses DEMO_EARTHQUAKES[0] as the latest event in the chatbot context.
Semgrep remote-property-injection at server/app.js:382 is a false positive (the key is a sha256-based `auth:user:<hex>`).
Strength: a careful MAGMA gateway (token caching, 1 h login cooldown, a timeout on every fetch, labelled demo fallback), strong headers, input validation and a real test suite.   Weakness: partial upstream failures in the multihazard snapshot are hidden as "no data", a 1.9k-line client main.js, no CI.
Confidence: medium   Not verified: runtime behaviour of the live deployment (static review only); whether the deployed Worker matches this commit; history not verifiable (shallow clone).
