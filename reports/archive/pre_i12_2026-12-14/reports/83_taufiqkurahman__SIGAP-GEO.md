### Josjis Horizon University (folder 83_taufiqkurahman__SIGAP-GEO)
Type: git   Parts: single Express server (server.js) + static page (public/index.html)   Stack: Node/Express 5, Upstash Redis, Leaflet, inline JS   Commit: 0b2951f 2026-12-13 21:57:51 +0700
Aspect: Implementasi (row 83, live row 82)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I2,I4,I9,I12,I15,I16,I18 | none | 1 (5+0-7 = -2, limited to 1) | I2: no .env.example/README while server.js:11-12,97-98 need APP_ID/SECRET_KEY/KV_*; I4: server.js:359-361 POST /api/geo-report multer upload with no auth; I9: no docs at all; I12: fetch() without timeout server.js:131,164,199,235,273; I15: MAGMA/BMKG/Redis logic inside route handlers server.js:160-541, frontend logic inline index.html:771-2222; I16: public/index.html 1815 HTML code lines with ~1450 lines inline JS, HTML 43% of code; I18: MAGMA base URL hard-coded server.js:125,165,200,236 and /tmp/uploads server.js:19 |

Flags: CRITICAL-SECURITY (unauthenticated upload, server.js:359-361; limited to image/* and 5 MB), PROPRIETARY (Upstash Redis hosted KV, Vercel; nothing documented), NO-HISTORY
Strength: MAGMA is called server-side only, with the token cached in Redis and a 1-hour login lock (server.js:83-156); every catch logs and returns 500, and the client shows error states. No tool findings (gitleaks, semgrep, osv all 0).
Weakness: no README, env template or tests; one flat server.js plus a 2225-line HTML page with inline scripts; no timeouts, rate limit, headers or central error handler.
Unlisted: duplicate dead root index.html; MAGMA token stored with no TTL and never cleared on 401 (server.js:146); upload URLs /uploads/* never served; debug console.log of Redis data; error.message returned to clients; /api/cek-ip-server exposes server IP.
Confidence: high   Not verified: history (shallow); Vercel runtime behaviour (no vercel.json); whether the live deploy matches this commit.
