### Siap Siaga ICT (folder 98_faridannas1196__siap-siaga)
Type: git (shallow, 1 commit)   Parts: Backend (Express+MySQL), Frontend (React/Vite), Chatbot (Next.js), ChatbotLokal (Python/Streamlit), legacy root server.js   Stack: node, python   Commit: f5856e4 2026-12-13 20:21 +0700
Aspect: Implementasi   Row 98 / live row 97

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I3,I8,I9,I10,I12,I13,I16,I17,I18,I19 | P3,P4,P7 | 1 (5+3-11 = -3, clamped to 1) | see below |

Mistakes:
- I1: server.js:37 has a real-looking VAPID private key (redacted, NO-W...) hard-coded as the fallback. It pairs with the public key at :36. gitleaks found 0 hits.
- I3: server.js:157-161 exposes `GET /api/test-email` with no auth. It sends an emergency flood email and push alert to all subscribers (:120-153). This is in the legacy root server. All Backend admin routes are protected.
- I8: osv flags runtime deps: Backend multer 2.2.0 (GHSA-535w..., 7.5), proxy-addr 2.0.7 (9.1), and Chatbot next 16.3.6 (9.5).
- I9: no dependency scan appears in any doc. There is no root README.
- I10: semgrep ERROR `detect-child-process` at server.js:388. `exec()` builds a shell string from `req.body.imageData`, so this is command injection. Semgrep also flags `insecure-innerhtml` at Frontend/src/components/DisasterMap.jsx:438, which puts user report text into innerHTML unescaped.
- I12: Backend/services/bmkgService.js:5 and Backend/services/gnewsService.js:190 call `fetch` with no timeout. The MAGMA and Open-Meteo calls do have timeouts.
- I13: Backend/services/riskService.js:71 `getLocationHazards(...).catch(() => null)` drops a MAGMA failure without logging it. The risk level is then computed without MAGMA hazards and returned with `success:true`. The user sees it as real data at Frontend/src/pages/DashboardUser.jsx:216-218 (it can read "Tidak ada indikator bahaya dominan").
- I16: Frontend/src/pages/admin/AdminKonten.jsx has about 1084 code lines, and JSX is about 50% of own code.
- I17: Frontend/dist/ (build output) is committed. Runtime user uploads in Backend/uploads/* are committed too.
- I18: Backend/services/magmaService.js:4 hard-codes the MAGMA base URL. `MAGMA_API_BASE_URL` in .env.example is never read.
- I19: ChatbotLokal/requirements.txt has only `>=` ranges and no lockfile. The root requirements.txt is unpinned.

Practices (there is no deploy config in the repo, so the Backend counts as the wired-up API):
- P3: query parameter bounds and validation at Backend/routes/magmaRoutes.js:52-60, riskRoutes.js:10-22, weatherRoutes.js:11-25, and the WMS allowlist in magmaService.js:152-181.
- P4: central error middleware at Backend/server.js:84-91 (`console.error` plus a consistent JSON 500), and every handler catch logs deliberately.
- P7: Backend/server.js:46-51 `GET /api/test` is a liveness check. This is borderline because it is named "test".

Flags: CRITICAL-SECURITY (VAPID private key, unauthenticated alert-blast endpoint and command injection, all in root server.js); PROPRIETARY (GNews API, Gmail SMTP, CARTO basemap key, Groq in the legacy server; no alternative documented); MOCK-DATA (server.js:318-343 serves hard-coded disaster news with fake "x Jam lalu" times, and :304-309 falls back to mock weather; this is the legacy server and probably not the live app); NO-HISTORY.
UNLISTED: open proxy / SSRF at server.js:523-567; possible IDOR at GET /api/reports/:id (only verifyToken); `error.message` leaked to clients; wildcard `cors()`; mock admin log page (AdminLogSistem.jsx); dead scripts (fix.js, patch_app.js, split.js, Backend/config/supabase.js).

Strength: the MAGMA integration is clean and server-side, with token reuse, a file cache, timeouts, a layer allowlist and caching. The Backend is layered (routes, controllers, models, services) and upload limits are sound.
Weakness: the legacy root server.js is still committed (injection, hard-coded key, unauthenticated blast endpoint). Other problems: no tests or CI, dist committed, a hard-coded MAGMA URL, and a silent MAGMA failure in the risk score.
Confidence: medium. The score is robust: without I1 and I3 (both from the legacy server) it is still 1.
Not verified: whether root server.js runs in production (no deploy config); exact scc per-file code count for AdminKonten.jsx (counted non-blank, non-comment lines by hand); live deployment.
