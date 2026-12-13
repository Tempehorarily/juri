### Lihat Kebunku Telyu (folder 47_RanzyahAdinata__ESDM-TaniLereng)
Type: git   Parts: FE (React 19/Vite) + BE (Express, Vercel function via api/index.js)   Stack: Node (npm workspaces), Supabase   Commit: ea3bea5 2026-12-13 18:52:34 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I12,I13,I16 | P1,P2,P3,P7 | 5 (5 + 4 - 4) | I9: README:225-228 lists only the `npm run audit:deps` command, docs/COMPLIANCE_CHECKLIST.md:17 "attach npm audit result" left unchecked. I12: backend/src/services/magmaService.js:122,:214 (MAGMA login/data fetch with no timeout); also magma.js:109,:915,:1035. I13: magmaService.js:59-61 `catch { return null; }`, :81-83 empty catch; frontend/src/context/WorkspaceContext.jsx:453 `.catch(() => {})` on sync. I16: frontend/src/pages/BerandaPage.jsx ~1430 code lines, JSX is 74% of own code. P1: app.js:49 `app.use('/api', apiRateLimiter)`. P2: app.js:19-23 helmet. P3: zod in workspace.js:134, auth.js:125, magma.js:189. P7: routes/health.js:7 `/api/health` |

Flags: none
Strength: Clean backend split (config/middleware/routes/services), MAGMA used only on the server with a token-reuse guard, two cache layers and stale-cache fallback, zod validation on all inputs, an allowlisted WMS proxy, admin routes behind auth plus a live role check, osv clean.
Weakness: No tests, CI or logging (the central error handler logs nothing). Several outbound calls, including the MAGMA ones, have no timeout. Errors are swallowed silently in the cache and sync paths. Page components are very large (1000-1500 lines).
Confidence: high   Not verified: I16 code-line count is approximate (scc.json has no per-file data, counted non-blank/non-comment lines by hand); history not checked (shallow clone); runtime behaviour not run.

UNLISTED (no points): README:186-192 publishes a shared demo login (redacted); README:212 names MAGMA_EMAIL/MAGMA_PASSWORD, which the code never reads; Supabase queries are inline in route handlers; admin user list has no pagination (admin.js:110-113).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 5 -> 4.** Mistakes now: I1,I9,I12,I13,I16. Practices now: P1,P2,P3,P7. Flags: CRITICAL-SECURITY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Vercel services: vercel.json 'backend' service root backend, entrypoint src/app.js (rewrite /api/(.*) -> backend); frontend service root frontend. backend/src/app.js is the live API.

- I1: no -> yes (changed). README.md:192 publishes a working demo account (email demo@... + password 'demo****' redacted) for the live app https://tanilereng.vercel.app (README.md:188 invites jurors to log in with it). gitleaks 0 hits; no other credential found.
- I13: yes -> yes (same). backend/src/routes/magma.js:800 `catch { // Try next local scope }` in GET /api/laporan (route :675) silently discards fetchMagmaEndpoint errors (MAGMA upstream/auth failure, which throws at magmaService.js:239/:272); then magma.js:804-813 returns 200 `{ data: { data: [] }, meta: { sumber: 'MAGMA Indonesia, PVMBG', ... } }`, so the client gets 'no ground-movement reports' as if real. Other old sites not I13: magmaService.js:59 (persistent cache read miss -> live fetch), :81 (cache write, best-effort), magma.js:140/:268 (geocode fallback labelled source 'preset'/'fallback'), :328 (try next Overpass mirror, optional enrichment), :981 (optional slope enrichment returns null), WorkspaceContext.jsx:453/476/589 (background sync side work).
- P1: yes -> yes (same). backend/src/app.js:49 app.use('/api', apiRateLimiter); backend/src/middleware/rateLimiter.js:7-15 express-rate-limit 60/min on all /api routes of the deployed backend.
- P2: yes -> yes (same). backend/src/app.js:19-23 helmet({crossOriginResourcePolicy:'cross-origin'}) applied globally in the deployed backend (explicitly added, not a framework default).
- P4: no -> no (same). Central handler exists (app.js:59-60, middleware/errorHandler.js:10-20 consistent JSON) but no logging: errorHandler does not log; the only console call in backend/src is the startup message server.js:5 (and server.js is not the Vercel entrypoint).
