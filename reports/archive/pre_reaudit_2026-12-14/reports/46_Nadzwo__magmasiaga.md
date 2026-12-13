### Berkat Ayah Bunda Pasti  Bisa (folder 46_Nadzwo__magmasiaga)
Type: git (shallow)   Parts: Express proxy server (server/, api/ Vercel function) + React/Vite PWA client + shared TS   Stack: Node 22, TypeScript, Express, React 19, Leaflet   Commit: ea0ad30 2026-12-13 20:21:49 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I18 | P2,P3,P5,P7 | 7 | I13: client/src/store/localStore.ts:161 `catch { /* ignore */ }` (also :139; server/magma.ts:454 login catch returns null, no log). I18: server/magma.ts:25 MAGMA base URL hard-coded, never overridable from env (server/index.ts:122, api/index.ts:8). P2: server/index.ts:43-67 helmet + vercel.json headers. P3: server/magma.ts:50-67 validateCoords used at server/index.ts:87. P5: 6 test files, 68 cases, 141 assertions on own code. P7: server/index.ts:74 /api/health |

Not counted: P1 (rate limiter only on /api/hazards/location, server/index.ts:86; summary/health unlimited), P4 (no central error handler), P6 (no CI).
UNLISTED: client fetch to own API without timeout (client/src/App.tsx:87); in-memory rate limiter on serverless.

Flags: none
Strength: Clean MAGMA proxy service (5 s timeout, single-flight login with cooldown, TTL cache with stale fallback, shape-checked normalisation, HTML sanitising) backed by real tests.   Weakness: Some silent catches in data persistence and login path; MAGMA base URL not configurable; no CI or central error handler.
Confidence: medium   Not verified: git history (shallow clone); runtime behaviour (static review only); P1 is a borderline call (limit covers the main data route but not the general API).
