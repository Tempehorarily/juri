### Pejioh Bala (folder 90_DandySultana__siaga_gampong)
Type: git   Parts: backend (Node/Express 5 TS), mobile (Expo React Native TS), landing (gitlink, not submitted)   Stack: node   Commit: 29b7ed0 2026-12-13 23:45:50 +0700
Aspect: Implementasi (row 90, live row 89)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I12,I13,I14 | P1,P2,P3,P4,P7 | 7 (5 + 5 - 3) | I12 backend/src/services/magmaClient.ts:162 (login fetch, no timeout); I13 magmaClient.ts:255-260 silent catch -> regionAggregator.ts:271,409-415 marks summary live while failed category keeps hard-coded baseline (fallbackSummaries.ts:62,93) -> app.ts:128; also openMeteoClient.ts:93-94 fake FALLBACK_WEATHER; I14 regionAggregator.ts:281,135-137,287 nested MAGMA fields with no shape check (magmaClient.ts:252 `as T`); P1 app.ts:69-81; P2 app.ts:52 helmet; P3 app.ts:21-38; P4 app.ts:262-268; P7 app.ts:84 |

Flags: PROPRIETARY (Firebase Cloud Messaging, notificationProvider.ts), PARTIAL-SOURCE (landing/ gitlink without .gitmodules), MOCK-DATA (baseline can be served as live on partial MAGMA failure), NO-HISTORY
Strength: Clean server-side MAGMA client (token reuse, 65-min login cooldown, Retry-After, TTL cache), zod validation, helmet, rate limit, central error handler, key-protected admin route.
Weakness: Silent MAGMA catch lets one failed category show hard-coded baseline under a "live" timestamp; no tests framework or CI; MAGMA responses trusted without shape checks.
Confidence: medium   Not verified: history (shallow); landing page source (missing); P1/P2/P4 counted from backend because it has no deploy config (only mobile/vercel.json for the API-less web client); I12 rests on one call.
UNLISTED: MAGMA secret sent in login query string (magmaClient.ts:157-160); CORS open when NODE_ENV defaults to development (app.ts:57, env.ts:25).


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. mobile/src/screens/HomeScreen.tsx has 863 code lines and TypeScript is 100% of own code, so I16 = yes. **Nilai Implementasi: 7 -> 6.**
