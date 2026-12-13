### bismillah kali ini menang (folder 76_Kaizaki-NZ__Lentera-Bumi-FE;76_masean24__Lentera-Bumi-BE)
Type: git   Parts: FE (Next.js 16) + BE (Fastify 5, TS)   Stack: node/TypeScript   Commit: FE 2cf8d96 2026-12-14 00:33 +0700; BE 8233796 2026-12-13 21:23 +0700
Aspect: Implementasi (row 76, live row 75)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I12,I16 | P1,P2,P3,P4,P5,P7 | 8 (5+5-2) | I12 BE src/worker/pushWorker.ts:142 webPush.sendNotification with no timeout, awaited sequentially (:659); I16 BE src/magma/normalizers.ts 1249 scc code lines (evakuasi.ts 1177). P1 BE src/app.ts:180-226 (general 120/min); P2 BE app.ts:164 helmet + FE next.config.ts:71-104 headers; P3 BE routes/v3.ts:63-125 zod; P4 BE app.ts:135-160 pino + :283 setErrorHandler; P5 BE tests 45 cases / 486 expects; P7 BE routes/v3.ts:870 /api/kesehatan |

Flags: none
Strength: Layered BE (client/service/normalizer/repository), timeouts and AbortSignal on all fetch calls, zod at both ends, rate limit, helmet/CSP, cache + stale fallback, real test suite.
Weakness: No CI; very large normalizer and route files; web-push sends without timeout. UNLISTED: FE proxy trusts client-supplied cf-connecting-ip/x-real-ip and forwards it as X-Client-IP (FE route.ts:51-56, BE rateLimit.ts:502-510), so the rate limit can be bypassed by spoofing the header.
Confidence: medium   Not verified: whether the live deploy matches the Dockerfiles; I12 rests on the web-push library call only (all fetches have timeouts); I13 borderline (sub-fetch .catch(() => null) in service.ts:296, location.ts:79, but upstream failures are logged in client.ts:743/779, so judged not hidden); history not verifiable (shallow).
