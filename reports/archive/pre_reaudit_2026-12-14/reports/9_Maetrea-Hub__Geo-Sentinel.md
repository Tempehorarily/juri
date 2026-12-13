### Tim Mundur (folder 9_Maetrea-Hub__Geo-Sentinel)
Type: git   Parts: BE (server, Node/Fastify/SQLite) + FE (web, React/Vite/Leaflet PWA)   Stack: node   Commit: d8db0f8 2026-12-13 17:21:35 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P1,P2,P3,P4,P5,P7 (6, capped 5) | 10 | P1 server/src/index.js:57-73 per-IP limiter 429; P2 index.js:36-55 CSP/XFO/nosniff/HSTS; P3 Fastify schemas index.js:200-216, 254-256, 297-309; P4 setErrorHandler index.js:79-92 + logger index.js:31; P5 server/test 68 cases / ~231 asserts on own modules; P7 GET /api/health index.js:117-125 |

Mistake checks (all "no"): gitleaks 0, osv 0, semgrep 0; .env.example present; no admin/upload routes; HTTPS app URL; MAGMA only server side (magma.js, config.js); npm audit result in README.md:283-288; all outbound calls use AbortSignal.timeout and stale-cache fallback (magma.js:110,187,265-269; external.js:36-50); largest file 758 lines; lockfiles present; scripts and imports resolve.

Flags: none
Strength: Careful MAGMA client (shared login at most once per hour, quota guard, Retry-After, stale-cache labels), schema validation on every route, security headers, rate limit, and 68 real tests.
Weakness: No CI. The fallback Overpass fetch in server/src/places.js:26 has no timeout (UNLISTED, because the committed asset makes it a fallback path). The migration catches in db.js:95-141 swallow every error (UNLISTED).
Confidence: high   Not verified: runtime behaviour (static review only); git history (shallow clone); semgrep could not parse 3 JSX files (AnalysisPage, Dashboard, VolcanoPage).


**Ruling 14 Dec:** I13 is strict; a silent discard in data/API code counts even when deliberate. Mistakes I13; practices P1,P2,P3,P4,P5,P7. **Score 9** (was 10).
