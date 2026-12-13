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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 1 -> 1.** Mistakes now: I2,I9,I12,I15,I16,I18. Practices now: none. Flags: NO-HISTORY,PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: No deploy config file in tree (git ls-files: .gitignore, README.md, index.html, package-lock.json, package.json, server.js; no vercel.json). App URL is on vercel.app and server.js:45 (process.env.VERCEL snapshot path), server.js:228 (listen only when not VERCEL) and server.js:239 (export default app) show the Express app in server.js is the deployed part serving index.html (server.js:32-36). README.md:9 deploy URL is a placeholder. Both parts reviewed.

- I1: no -> no (same). gitleaks.json: 0 hits. server.js:62-65 reads MAGMA_APP_ID/MAGMA_SECRET_KEY from process.env only; README.md has no demo login (app has no login); grep of README.md/index.html for password/email/login found only the displayed server.js snippet using process.env (index.html:1587-1660).
- I13: no -> no (same). No silent swallow that hides a failure. server.js:137-139 snapshot write catch logs (console.warn) and is best-effort side work. server.js:147-163 logs and returns snapshot labelled source LOCAL_SNAPSHOT with savedAt, else 502. server.js:222-224 logs and returns 502. index.html:3102-3110 catch in connectAndSyncLiveProxy: in silent startup mode (index.html:3203) no toast, but the UI keeps the visible DEMO badges (index.html:433-435, 596-598) and the label 'DEMO / DEMONSTRATION DATASET' (index.html:855), which are only switched to LIVE MAGMA on success (index.html:3076-3089), so demo data is not presented as real. index.html:1627,1653 are inside a <pre> code snippet displayed as text (index.html:1587), not executed. index.html:3123 clipboard copy catch is UI side work with a fallback.
- P1: no -> no (same). server.js (whole file, 239 lines) has no rate-limit middleware; only cache TTLs for outbound MAGMA calls (server.js:39-42), which do not count.
- P2: no -> no (same). No helmet/security headers/CSRF in server.js; server.js:183-186,217-220 set only data-source/cache headers; no vercel.json headers.
- P4: no -> no (same). console.log/warn in handlers (server.js:94,138,148,223) but no central error handler (no app.use((err,req,res,next)) in server.js); each route has its own try/catch.
