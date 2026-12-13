### USU Sang Puncak (folder 10_secretone12__puncak-siaga)
Type: git (shallow, 1 commit)   Parts: backend (Express 5 + SQLite), frontend (React 19 + Vite + Leaflet)   Stack: node   Commit: 0e24a79 2026-12-13 17:14:42 +0700
Aspect: Kualitas implementasi teknis (Implementasi)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P1,P2,P3,P4,P7 | 10 (5 + 5 - 0) | P1 backend/src/app.js:27-36 (express-rate-limit on /api/); P2 app.js:19 helmet(); P3 zod in routes/volcanoes.js:12-25, locations.js:9-54, shelters.js:10-20; P4 app.js:43-50 central 404/500 handlers + console.error, logs in routes; P7 routes/system.js:13 /api/v1/health. Deploy: backend/Dockerfile (CMD npm start -> src/app.js), frontend/vercel.json |

Mistake checks (all 20 "no"): gitleaks 0, semgrep 0, osv 0; .env.example in both parts; MAGMA login/calls only server-side (services/magma/auth.js:94-99, client.js:23-26); every outbound fetch has AbortSignal.timeout; failures logged/re-thrown or returned as 502 / is_stale flag shown in UI (frontend/src/ui.jsx:22); lockfiles in both parts; npm audit result in README section 8; largest file 422 lines; no junk committed.

Flags: NO-HISTORY (shallow clone)
UNLISTED: backend/src/routes/system.js:63,76 nulls optional location/shelter enrichment of the offline bundle with no log (the frontend never asks for it with coordinates, reports.jsx:197); no tests or CI (P5/P6 missing).
Strength: Clean service layer, zod validation on every input, timeouts and stale-cache handling throughout, helmet + rate limit + central error handler.   Weakness: No automated tests and no CI.
Confidence: high   Not verified: Git history (shallow); which host (Railway or HF Spaces) actually runs the backend. Both use backend/Dockerfile, so P1/P2/P4 hold either way.
