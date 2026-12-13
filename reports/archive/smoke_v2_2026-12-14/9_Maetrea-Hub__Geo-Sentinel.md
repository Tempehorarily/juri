### Tim Mundur (folder 9_Maetrea-Hub__Geo-Sentinel)
Type: git   Parts: server (backend) + web (frontend)   Stack: Node.js/Fastify + SQLite, React 19/Vite   Commit: d8db0f8 2026-12-13 17:21:35 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I18 | P1,P2,P3,P4,P5,P7 | 8 (5 + 5 - 2) | I13: server/src/routes-analysis.js:181-183 empty catch `/* lewati */` in CAP feed route; server/src/alerts.js:736 `.catch(() => {})`. I18: server/src/exposure.js:14 Overpass host hard-coded with no env override (README says edit the source); routes-analysis.js:200 MAGMA host in feed link. P1: index.js:57-72 per-IP 429 limiter on /api. P2: index.js:36-55 CSP/nosniff/XFO/HSTS. P3: Fastify schemas index.js:110-114, 200-217, 297-310. P4: index.js:31 logger + index.js:79-92 setErrorHandler. P5: 8 test files, 68 cases, about 231 assertions on own modules. P7: index.js:117-125 /api/health. |

Flags: none
Strength: Careful MAGMA client (one login per hour, kept token, local quota, Retry-After, timeouts, stale cache fallback) with a clean service layer, schema validation, security headers, rate limiting and a real test suite.
Weakness: No CI. A few errors are swallowed silently. The Overpass endpoint is hard-coded.
Confidence: high   Not verified: whether the tests pass (they were not run); semgrep could not parse 3 JSX files (AnalysisPage.jsx, Dashboard.jsx, VolcanoPage.jsx). UNLISTED: places.js:26 has no fetch timeout (build/fallback path only); the in-memory rate-limit map is cleared every 10 min.


**Juror ruling (14 Dec 2026):** I18 narrowed; Overpass is a public endpoint and MAGMA base is overridable (config.js:20). Mistakes I13; practices P1-P5,P7. **Final score: 9** (was 8).
