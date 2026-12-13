### semoga adam lekas pulih, feat. natha (folder 106_kikirpl__rewindu)
Type: git   Parts: server (Fastify + Socket.IO), web (Vite TS), shared, tools   Stack: TypeScript/Node 22, Fastify, Socket.IO, zod, node:sqlite, MapLibre   Commit: 8c1516d 2026-12-13 23:08:13 +0700
Aspect: Implementasi (row 106, live row 105, double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I12 | P1,P2,P3,P4,P5 | 9 | I12: apps/server/src/magma/client.ts:42,61 fetch with no timeout (globalThis.fetch, cli/index.ts:57). P1: @fastify/rate-limit server.ts:97 on login fasil.ts:24 and public join peserta.ts:9-11, socket token bucket 5 events/s socket.ts:266-276. P2: helmet + explicit CSP server.ts:80-95. P3: zod fasil.ts:9-10,25; socket.ts:13-19,297,312. P4: pino logger server.ts:67-78 + central socket wrapper `aman` socket.ts:47-54. P5: 29 vitest files, ~329 cases, ~1093 expects on own modules. |

M = 1, P = 5 → 5 + 5 - 1 = 9.

Flags: none
Deploy: no deploy config; a local laptop server started with `npm start` (README B.2). P1/P2/P4 were taken from that runnable server part.
Strength: A clean layered TypeScript server with zod validation everywhere, hashed access codes, helmet CSP, rate limits, MAGMA token/login discipline, and a large real test suite.
Weakness: MAGMA calls (admin CLI) have no request timeout. There is no CI and no health endpoint.
Unlisted: tools/konten-semeru/uji-sesi.mjs:15 polls a non-existent /api/health. Authenticated REST routes (/api/fasil/*, /api/status-terkini) have no rate limit.
Confidence: medium (P1 is borderline: limits cover login, the public join route and all socket events, but not the authenticated REST routes).
Not verified: history (shallow clone). Runtime behaviour was not run (static review only). gitleaks hits at tools/konten-semeru/susun-skenario.mjs:18-20 were judged to be sha256 snapshot keys, not secrets.
