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
