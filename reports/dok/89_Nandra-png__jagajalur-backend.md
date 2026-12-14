### sunib sprint (folder 89_Nandra-png__jagajalur-backend;89_Nandra-png__jagajalur-frontend)
Type: git   Parts: BE (README only), FE fullstack (Next.js BFF)   Stack: Next.js 16 / React 19 / TypeScript   Commit: BE afeadc6 2026-12-12; FE 92d1d79 2026-12-14
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8,D10,D11 | Q2,Q6,Q7 | 5 | D8 frontend/README.md:46 `bash scripts/dev-backend.sh` (backend repo holds only README.md); D10 README.md:106 "Unggah GPX belum ada" vs GateBoardClient.tsx:412-414,842 + api/gates/[id]/trails/route.ts, README.md:104-105 vs backend/source.ts:425-431, setup-and-running.md:148 "86 tests" vs 93; D11 setup-and-running.md:294-295 link to missing jagajalur-backend/docs/setup-and-running.md; Q2 setup-and-running.md:199-212; Q6 :166-268 + :143-150,296-297; Q7 :272-283 |

Not mistakes: D1 README.md:1-5,94-100; D2 setup-and-running.md:32-138; D3 README.md:58-65 + .env.example; D4 N/A (no MAGMA call in submitted code); D5 setup-and-running.md:12-28; D6 docs/komponen.md:9-19 (9/9, 100%); D9 docs/audit/npm-audit.txt:4-14. D7 HELD, Q5 DROPPED.

Flags: PARTIAL-SOURCE (backend repo is a 1-line README; docs describe a Fastify + PostgreSQL API that was not submitted). UNLISTED: setup-and-running.md:116-118 demo login in docs (email + pointer to file with the password).
Strength: thorough setup guide with file-by-file map, troubleshooting table, full component list and npm audit evidence.   Weakness: docs refer to a backend that is not in the submitted source, and the README feature status is out of date versus the code.
Confidence: medium   Not verified: backend claims (port 4000, Fastify/PostgreSQL, endpoints) since no backend code; Q2 is borderline (no request/response example).
