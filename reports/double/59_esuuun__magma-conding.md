### Conding (folder 59_esuuun__magma-conding)
Type: git (shallow, 1 commit)   Parts: server (Express/TS) + web (React/Vite) + packages/core, Vercel function api/index.mjs   Stack: Node/TypeScript, SQLite   Commit: 5e97558 2026-12-13 22:52 +0700
Aspect: Implementasi (row 59, live row 58)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P2,P3,P4,P5,P7 | 10 | P2 app.ts:24-35 helmet + managerAuth.ts:55-61 CSRF; P3 zod at cekIzin.ts:146,167, demo.ts:31, manager.ts:45,163, reread.ts:82; P4 central handler app.ts:70-76 with console.error; P5 core.test.ts + flow.test.ts (25 cases, 72 expects, against fakeMagma); P7 GET /api/health tilesHealth.ts:8. Deploy = vercel.json -> api/index.mjs -> apps/server/dist/app.js |

Mistake checks: all 20 no/N-A. Placeholders and test values only (gitleaks 3 hits: .env.example, vitest.config.ts, flow.test.ts); MAGMA only server-side with AbortSignal.timeout (magmaClient.ts:70,143), a 1-login/hour guard and an encrypted token store; osv 0; docs/dependency-audit.txt present; the semgrep ERROR (gcm-no-tag-length, tokenVault.ts:19) is not injection/deser/TLS; largest file 438 lines; root package-lock.json covers all workspaces; all start/Docker/Procfile/Vercel entries resolve.
I13 checked: workerEngine.ts:52 (post left "unchecked", shown as "Belum bisa dicek", and the failure is logged by logFetch magmaClient.ts:146/149), workerEngine.ts:220 (optional CCTV, also logged), webhookService.ts:31 (recorded as webhook_failed), UI catches (lib.ts:48, TicketPage.tsx:56, MyOrdersPage.tsx:30) are best-effort. None hides a failure behind fake data.
P1 = no (borderline): express-rate-limit only on the partner API (partnerAuth.ts:10, used at cekIzin.ts:145,164), demo bookings (demo.ts:22) and login (manager.ts:18). There is no global limiter: public, reread, manager, tiles-proxy and health routes are unlimited. P6 = no (no CI).

Unlisted: scripts/magma-token.mjs:17 has no timeout (manual one-off tool); seed.ts:11 commits a bcrypt hash of the default demo password, and docs/SECURITY_AUDIT.md:20 admits the plaintext was in earlier git history; the rate limiter and DB are per Vercel instance; some read SQL sits in the route handlers.
Flags: NO-HISTORY
Strength: clean layered server (services + shared core), zod on every write route, helmet+CSRF, server-only MAGMA client with timeouts/token cache/throttle, real integration tests against a fake MAGMA.   Weakness: no CI; rate limiting covers only the partner API, demo and login routes, not the general API.
Confidence: high (P1 borderline; with P1=yes the score is still 10)   Not verified: git history (shallow); whether the live Vercel deploy sets DEMO_MANAGER_PASSWORD; PDFs (PRD/TSD) not read since I9 is settled by docs/dependency-audit.txt.
