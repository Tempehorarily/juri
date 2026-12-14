### sunib sprint (folder 89_Nandra-png__jagajalur-backend; 89_Nandra-png__jagajalur-frontend)
Type: git   Parts: backend (README only), frontend (Next.js 16 fullstack, Route Handlers as BFF)   Stack: TypeScript / Next.js 16 / React 19 / maplibre-gl   Commit: backend afeadc6 2026-12-12; frontend 92d1d79 2026-12-14
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | none | 5 | K1 no: the in-memory store (src/lib/store.ts:626-635) is only the demo mode, used when BACKEND_URL is empty (src/lib/backend/client.ts:15-20); K2 UNVERIFIABLE: the database code is in the backend, which was not submitted; K3 no: the seed levels (store.ts:176) are labelled "Data contoh · bukan data MAGMA" (GateBoardClient.tsx:371); K4 no: CPD dup_pct=0.2; K5 N/A: no proprietary components (maplibre + OpenFreeMap/EOX/AWS public tiles). S1-S7 no: no compose file, migrations, startup config check (the secret checks run lazily, session.ts:21, crypto.ts:8), MAGMA calls, CI, dependency bot or monitoring |

Flags: PARTIAL-SOURCE (the backend repo has only a 1-line README; the Fastify + PostgreSQL API is not submitted). No PROPRIETARY components.
Strength: one place switches between the demo store and the API (src/lib/backend/source.ts), and the demo data is clearly labelled as such.
Weakness: the backend (database, MAGMA access) is missing, and there is no pipeline, compose file or startup config check.
Confidence: medium   Not verified: where the backend stores data, its schema and its MAGMA client (code not submitted); the deploy target (no deploy config).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Main session: K2 set to no by ruling R12.
- Score now: **4** (M: K3; P: -). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.

## Update 14 Dec 2026: Toni's answers Q-A/Q-B
- Main session: K3 no under Toni ruling Q-B.
- Score now: **5** (M: -; P: -).
