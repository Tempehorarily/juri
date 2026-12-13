### USU Sang Puncak (folder 10_secretone12__puncak-siaga)
Type: git   Parts: backend (Express 5 + SQLite) / frontend (React 19 + Vite + Leaflet)   Stack: node   Commit: 0e24a79 2026-12-13 17:14:42 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P1,P2,P3,P4,P7 | 10 (5 + 5 - 0) | P1 backend/src/app.js:27-36 express-rate-limit on /api/; P2 app.js:19 helmet(); P3 zod in routes/locations.js:9-12, shelters.js:10-15, volcanoes.js:15-18; P4 central handler app.js:47-50 + 404 app.js:43 + sync_logs (services/magma/sync.js:33); P7 routes/system.js:13 /api/v1/health. Clean: gitleaks 0, semgrep 0, osv 0 (both lockfiles scanned), timeouts on all outbound fetch (magma/client.js:26, auth.js:99, overpass/shelters.js:104, frontend api.js:27), npm audit in README section 8, MAGMA server-side only. |

Flags: none
Strength: Clean layering (routes -> services -> db), zod validation on every route, timeouts plus error mapping on every outbound call, SQLite cache with stale fallback, and token reuse with a login guard.
Weakness: No tests (P5) and no CI (P6). The offline-bundle route drops errors without logging them (system.js:63,76; UNLISTED). The MAGMA login puts the secret in the URL query (auth.js:93-95; UNLISTED).
Confidence: high   Not verified: runtime behaviour (static review only). I13 is borderline: catches in system.js:63,76 set the result to null without logging, but the null is visible in the response, so it was judged a deliberate degradation, not a swallow.
