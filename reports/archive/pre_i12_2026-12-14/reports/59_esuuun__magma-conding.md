### Conding (folder 59_esuuun__magma-conding)
Type: git   Parts: server (Express/TS) + web (React/Vite) + core package, deployed on Vercel (api/index.mjs)   Stack: Node 24, TypeScript, node:sqlite, zod   Commit: 5e97558 2026-12-13 22:52:41 +0700
Aspect: Implementasi (row 59, live row 58)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13 | P2,P3,P4,P5,P7 | 9 | I13: apps/web/src/pages/MyOrdersPage.tsx:30 `.catch(() => ({ bookings: [] }))` then :68-71 shows "Belum ada pesanan" as if real. P2: app.ts:24-35 helmet + managerAuth.ts:51-57 CSRF. P3: zod in cekIzin.ts:146, manager.ts:45,163, demo.ts:31, reread.ts:177. P4: app.ts:70-76 central handler + console.error/fetch log. P5: 25 cases / 72 expects (core.test.ts, flow.test.ts). P7: tilesHealth.ts:8 /api/health. Deploy: vercel.json -> api/index.mjs -> apps/server/dist/app.js. |

Flags: NO-HISTORY
Strength: Clean layering (routes / services / core package), all MAGMA calls server-side with timeouts, token caching and login throttle, zod validation, helmet + CSRF, real integration tests against a fake MAGMA.
Weakness: One silent empty-state swallow in the client (sample orders list); rate limit only on partner/demo/login routes, not the general API; no CI.
Confidence: medium (P1 borderline: limiter on the partner API, demo booking and login only; I13 rests on a single client-side swallow).
Not verified: git history (shallow clone; docs/SECURITY_AUDIT.md:20 says a demo password was once in history); live deploy env values.
UNLISTED: semgrep gcm-no-tag-length tokenVault.ts:19; hard-coded fallback token expiry date magmaClient.ts:105; decryptSecret accepts plaintext (tokenVault.ts:15-17); SQLite in /tmp on Vercel (documented).


## Juror check after double scoring (14 Dec 2026)
I13 = no. MyOrdersPage.tsx:30 only loads demo SAMPLE orders when the phone has none; on failure the page shows "Belum ada pesanan", which is true for that phone, so no real data is hidden. TicketPage.tsx:56 is a quiet background re-check of a ticket that already loaded (best-effort refresh; offline state is shown at :88). Not I13. **Nilai Implementasi: 9 -> 10.**
