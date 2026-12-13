### kijangbuana (folder 26_irfanferdynansyah__volcanex-kijangbuana)
Type: git   Parts: FE (single index.html) + BE (Express proxy server.js)   Stack: Node/Express + vanilla HTML/JS (Leaflet, Chart.js, Tailwind CDN)   Commit: 5aaee6f 2026-12-13 17:51:21 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I2,I7,I9,I12,I15,I16,I18 | none | 1 (5 + 0 - 7 = -2, clamped to 1) | I2: no .env.example (README.md:28 claims one); I7: browser loads MAGMA-host WMS directly index.html:1920-1922,2465-2481 (public, no creds); I9: no dependency scan in docs; I12: fetch without timeout server.js:128,169,256, index.html:3049; I15: fetch/cache/file IO inside route handlers server.js:154-218,224-279 and fetch+DOM in index.html:3043-3110; I16: index.html 2802 code lines = 94% of own code, ~1385 lines inline JS; I18: own backend URL hard-coded http://localhost:3001 index.html:1532,1921, always used at 3044-3049 |

Flags: NO-HISTORY, PROPRIETARY (Esri World Imagery tiles, index.html:2460)
UNLISTED: express.static(__dirname) serves repo root incl. magma_snapshot.json (server.js:85,100); unguarded JSON.parse in catch (server.js:204); unchecked WMS params forwarded (server.js:231,256); own /api/wms proxy unused by frontend; innerHTML sinks with remote values (index.html:3060,3134,3178); lucide@latest unpinned; README lists missing .env.example and docs/.
Strength: MAGMA credentials only on the server, token cached 55 min, data cache 2 min with snapshot fallback, layer allowlist on the WMS proxy.
Weakness: no practices at all (no tests, CI, validation library, central error handler, health route); the deployed frontend points at localhost and almost all code is one 3200-line HTML file.
Confidence: high   Not verified: history (shallow clone); whether the Vercel deployment uses a different build (only the repo was read); I7 judgement on a public credential-free WMS endpoint (score is 1 either way).


**Ruling 14 Dec:** public MAGMA WMS tiles in the client are not I7 (CRITICAL-SECURITY flag for that removed). Mistakes I2,I9,I12,I15,I16,I18; practices . **Score 1** (was 1).
