### USU Sang Puncak (folder 10_secretone12__puncak-siaga)
Type: git   Parts: backend (Express 5 + SQLite), frontend (React 19 + Vite)   Stack: node   Commit: 0e24a79 2026-12-13 17:14:42 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I18 | P1,P2,P3,P4,P7 | 9 | I18: backend/src/services/overpass/shelters.js:6-10 Overpass mirror URLs hard-coded, no override. P1: app.js:27-36 express-rate-limit on /api/. P2: app.js:19 helmet(). P3: zod safeParse in every route (volcanoes.js:15-23, locations.js:44-54, shelters.js:10-19, system.js:37-39). P4: app.js:43-50 404 + central JSON error handler, logSync sync.js:33-38 persisted job logs + console.error/warn. P7: routes/system.js:13-33 /api/v1/health. |

Facts behind the 9: gitleaks 0, semgrep 0, osv 0 high/critical; .env.example in both parts; MAGMA only server-side (auth.js, client.js); every fetch has AbortSignal.timeout (auth.js:99, client.js:26, shelters.js:104, frontend api.js:27); 429 cooldown + 1 login/61 min guard (client.js, auth.js:84-88); stale-cache fallback (hazard.js:71-81); response shapes checked (Array.isArray in sync.js, validPayload in frontend api.js:11-22); clear service layer; largest file 422 lines; npm audit result in README section 8; lockfiles present. Missing: no tests (P5), no CI (P6).

Flags: none
Strength: Clean layered Express backend with zod validation, helmet, rate limiting, timeouts, token reuse and stale-cache fallback everywhere.
Weakness: No tests and no CI at all; Overpass endpoints hard-coded.
Confidence: medium (P4 accepted on central handler + sync_logs logging without a logger library; I18 rests on public Overpass mirror URLs; I13 judged as explicit fallbacks, not swallowing)
Not verified: runtime behaviour (static review only); history (shallow clone); contents of docs/*.png beyond README text.
UNLISTED: MAGMA app_id/secret_key sent as query params (auth.js:93-95, per MAGMA docs); OSM tile URL hard-coded (frontend/src/map.jsx:16); system.js:63,76 errors turned into null without logging; npm `test` scripts are the npm-init default.


**Juror ruling (14 Dec 2026):** I18 narrowed (Overpass mirrors are public endpoints); P4 with console logging plus central handler accepted. Mistakes none; practices P1,P2,P3,P4,P7. **Final score: 10** (was 9).
