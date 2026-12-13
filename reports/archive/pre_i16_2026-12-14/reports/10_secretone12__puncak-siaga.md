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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 10 -> 10.** Mistakes now: none. Practices now: P1,P2,P3,P4,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Frontend on Vercel (frontend/vercel.json:3-5 SPA rewrite; README.md:5 live URL puncak-siaga.vercel.app) calling the backend on Railway via Docker (README.md:56 'Vercel (Frontend HTTPS) dan Railway + Docker (Backend HTTPS)'; frontend/src/api.js:3 default base https://puncak-siaga-production.up.railway.app/api/v1; backend/Dockerfile:23 CMD npm start -> backend/src/app.js). The backend is the deployed part that serves the team's own API, so P1/P2/P4 are judged there.

- I1: no -> no (same). reports/tool_output/10_secretone12__puncak-siaga/gitleaks.json is [] (0 hits); only .env.example files tracked, with empty MAGMA_APP_ID/MAGMA_SECRET_KEY (backend/.env.example:7-8); secrets read from env (backend/src/config/env.js:17); no login exists in the app and no demo credentials in README/docs; grep for password/secret/token literals in source and docs found none.
- I13: no -> no (same). backend/src/routes/system.js:63-65,76-78 catch -> null for location/shelter enrichment inside the offline bundle only when lat/lng are sent; the live frontend never sends them (frontend reports.jsx:197). Optional enrichment, excluded by the I13 rule. [juror assistant override of subagent yes]
- P1: yes -> yes (same). backend/src/app.js:27-36 express-rate-limit mounted on '/api/' (120 req/min, standard headers); all routers mounted under /api/v1 at app.js:38-41, so the general API of the deployed Railway backend is covered.
- P2: yes -> yes (same). backend/src/app.js:19 app.use(helmet()) in app code of the deployed backend (security headers on the team's own API responses). frontend/vercel.json sets no headers, but that is not needed for this point.
- P4: yes -> yes (same). Central handlers in the deployed backend: 404 JSON handler backend/src/app.js:43-45 and error handler app.js:47-50 (console.error('[SERVER ERROR]') + consistent JSON 500). Deliberate tagged logging in routes (e.g. routes/shelters.js:45 console.error('[SHELTERS]') with consistent JSON 502) and cron error logging services/magma/sync.js:258-260.
