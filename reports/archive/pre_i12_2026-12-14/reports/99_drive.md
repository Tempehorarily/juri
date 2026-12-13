### HIMAFI WAHANA EXPRESS (folder 99_drive)
Type: drive (zip, extracted)   Parts: FE (static HTML/JS, Vercel) + BE (Node/Express on Vercel serverless, PostgreSQL)   Stack: vanilla JS ES modules + Leaflet; Express 4, zod, helmet, express-rate-limit, pg, web-push   Commit: drive/zip
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I12 | P1,P2,P3,P4,P5,P7 | 8 (5 + 5 - 2) | I9: no dependency scan result in README.md/BACKEND.md/backend/README.md/backend/docs/api.md. I12: browser fetches with no timeout in src/js/core/geo.js:62 and :51 (Nominatim), src/js/core/auth.js:60, src/js/core/api.js:149 (all backend calls have timeouts). P1: backend/src/app.js:24 apiLimiter on all /api (rateLimit.js:17). P2: app.js:14 helmet(). P3: middlewares/validate.js:8 zod, used in auth.routes.js:33, kerawanan.routes.js:17 and others. P4: app.js:21 morgan + app.js:27 errorHandler (errorHandler.js:9-31). P5: backend/tests, 39 cases, 127 assertions. P7: health.routes.js:16, mounted at routes/index.js:30. Deploy: backend/vercel.json goes to api/index.js, then src/app.js. |

Flags: NO-HISTORY (Drive zip); PROPRIETARY (optional Google Cloud Translation, with LibreTranslate as the documented alternative; optional Telegram Bot API)
Strength: Mature backend. Server-side MAGMA client with a DB-shared token and a 1x/61-min login gate. Every server outbound call has a timeout. Two-layer cache and a labelled archive fallback. zod on all write routes. RBAC re-checked against the DB. Real tests.
Weakness: No dependency-scan result in the docs. Browser-side fetches (Nominatim, auth, send) have no timeout. No CI test step (the only workflow is a cron ping).
Confidence: medium. I12 rests only on browser-side calls (all backend calls have timeouts). I18 (config.js backend URL map, which has a localStorage override) and I13 (push.js:43 pushStatus returns "not subscribed" when the status check fails) were judged "no" but are borderline.
Not verified: whether the live frontend actually uses backend/vercel.json, i.e. sievert-api.vercel.app (README.md:9 says so). Integration tests need Postgres (not run). Only a sample of the 233 semgrep innerHTML hits was checked for esc().
UNLISTED: the frontend vercel.json sets no security headers; the rate-limit store is per instance in memory.
