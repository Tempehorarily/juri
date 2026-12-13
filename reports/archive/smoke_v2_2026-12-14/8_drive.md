### Let Lumpoe (folder 8_drive)
Type: drive (2 zips, extracted)   Parts: FE (magma-app, React 19 + Vite) / BE (magma-backend, Express 4)   Stack: node   Commit: drive/zip (zip entries 2026-12-13)
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I3,I5,I12,I13 | P4,P7 | 3 | I3 systemRoutes.js:43-46 POST /api/system/cache/clear and :191-197 DELETE /history/location, no auth anywhere; I5 systemRoutes.js:243-250 whole req.body stored as push subscription (only `endpoint` presence checked, later used as push target notifications.js:82), :159-172 free fields stored unchecked; I12 Peta.jsx:260,275 geocoder fetch with no timeout, client.js:136 login fetch no timeout; I13 notifications.js:83-87 catch drops all push errors except 404/410 silently. P4 server.js:21-28 request logger + server.js:56-64 404 + central error handler; P7 server.js:46-48 /health |

Not mistakes: I1 (gitleaks hits SigapContext.jsx:22,24 are localStorage key names), I2 (.env.example in both parts), I8 (osv 0 vulns on both lockfiles), I9 (PDF section 4.4 shows npm audit for FE and BE), I10 (semgrep 0), I11/I14 (backend try/catch + optional chaining, FE guards), I15 (routes/services split, FE api layer), I16 (Peta.jsx 1692 lines = ~18% of JSX), I17 (no build output/node_modules in zips), I18 (env with fallbacks, VITE_API_BASE override), I19 (package-lock x2), I20 (start scripts resolve). I4 N/A (no uploads). I6 UNVERIFIABLE (sheet URL has no scheme).

Flags: CRITICAL-SECURITY (unauthenticated cache-clear / history-wipe routes), PROPRIETARY (Google Maps satellite tiles Peta.jsx:952-957, Beranda.jsx:712), MOCK-DATA (fallbackData.js invented VAR/VEN/VONA reports attributed to PVMBG posts, shown when the backend is down; client.js drops the isFallback marker, no UI label found), NO-HISTORY
UNLISTED: err.message returned to clients (server.js:63); unbounded cache keyed on arbitrary client query; single JSON-file store rewritten per request, global (not per user) watchlist/history; README links a missing DOKUMENTASI_LOMBA.md; BMKG and geocoder URLs hard-coded.

Strength: A clean backend proxy with a services layer, timeouts on every server-side call, token reuse with a 1-login-per-hour guard, a cache plus a last-known fallback, a /health route and npm audit in the docs.
Weakness: State-changing system routes have no auth and accept unvalidated bodies. There are no tests and no CI. Client-side geocoder calls have no timeout.

Confidence: medium (I13 and P4 are borderline: the catch in the push loop is partly intentional, and the logging is console-based with a real central handler. I13 no would give 4. P4 no would give 2)
Not verified: runtime behaviour, the deployed app (static only), git history (Drive zip), the 2 JSX files semgrep could not parse (Peta.jsx and Beranda.jsx, which I read by hand for outbound calls).


**Juror ruling (14 Dec 2026):** P4 with console logging plus central handler accepted. No change. **Final score: 3.**
