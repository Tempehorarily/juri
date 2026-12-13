### semoga adam lekas pulih, feat. natha (folder 106_kikirpl__rewindu)
Type: git (shallow)   Parts: server (Fastify + Socket.IO), web (Vite/MapLibre), shared, tools   Stack: TypeScript/Node 22, npm workspaces   Commit: 8c1516d 2026-12-13 23:08:13 +0700
Aspect: Implementasi (row 106, live row 105)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I12 | P1,P2,P3,P4,P5 | 9 (5 + 5 - 1) | I12: apps/server/src/magma/client.ts:42,61 MAGMA fetch with no timeout/AbortSignal. P1: routes/peserta.ts:9-11, routes/fasil.ts:24, realtime/socket.ts:266-276 (token bucket on all socket events). P2: server.ts:80-95 helmet + CSP. P3: zod in routes/fasil.ts:9-10 and realtime/socket.ts:13-19,297,312. P4: pino logger server.ts:69-77 + central socket handler wrapper realtime/socket.ts:47-54. P5: 29 test files, ~332 cases, ~1093 assertions (e.g. apps/server/test/auth.test.ts:14-39). |

Not counted: P6 (no CI or lint config), P7 (no health route; tools/konten-semeru/uji-sesi.mjs:15 polls a /api/health that does not exist).
Gitleaks: 3 hits in tools/konten-semeru/susun-skenario.mjs:18-20 are sha256 snapshot file keys, not secrets. Semgrep: 1 ERROR (react-insecure-request, local test script, not an I10 class). osv: 0.
Deploy: no deploy config. The app runs as a local LAN server on a laptop (`npm start`), and the sheet's APP_URL is the repo link. P1/P2/P4 are taken from apps/server, the only runnable server.
Flags: none
UNLISTED: the tool script polls /api/health, which does not exist. The authenticated facilitator HTTP routes have no rate limit.
Strength: clean layering (routes, store, scenario, magma, auth, cli). MAGMA is called only from the server-side admin CLI, with token reuse, an outbound rate limiter and Retry-After handling. zod is used everywhere, and the test suite is large and real.
Weakness: outbound fetches to MAGMA (and DEM tiles) have no timeout. There is no CI.
Confidence: medium (P1 and P4 are borderline: the rate limits cover the join API and socket events but not the authenticated facilitator HTTP routes; the HTTP error handler is the framework default, while the socket layer has a team-written central handler).
Not verified: git history (shallow clone); the runtime behaviour (static review only).
