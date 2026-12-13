### sunib sprint (folder 89_Nandra-png__jagajalur-backend;89_Nandra-png__jagajalur-frontend)
Type: git (2 repos)   Parts: BE (empty, README only) + FE (Next.js 16 with BFF Route Handlers)   Stack: TypeScript/Next.js, zod, vitest   Commit: BE afeadc6 2026-12-12; FE 92d1d79 2026-12-14 00:30 +0700
Aspect: Implementasi   Row 89 (live 88)   APP_URL: a GitHub link (https://github.com/firjaabiyu/starterJagaJalur), not a deployed app; not fetched.

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16,I20 | P2,P3,P5 | 5 + 3 - 3 = **5** | I13 src/lib/backend/source.ts:145-150 `return []` on backend failure, then api/gates/route.ts:14-21 returns 200 with an empty list; I16 src/lib/store.ts 1692 scc code lines; I20 README.md:46 `bash scripts/dev-backend.sh` in the backend repo, which has only README.md; P2 src/middleware.ts:14-36 CSP + next.config.ts:9-22; P3 zod in trips/route.ts:10-21, checks/route.ts:9-15; P5 13 vitest files, about 93 cases and 168 expects (backend-adapter.test.ts 15/52) |

Not mistakes (read): gitleaks 0; .env.example present; all mutating routes need a session (trails/route.ts:12-23); zod and upload type/size checks; timeouts on every server fetch (client.ts:98); osv 0; npm audit in docs/audit/; the semgrep innerHTML hit at peta-engine.js:186 is escaped via esc() (line 12).
Practices not met: P1 (rate limit only on login, cards and ack); P4 (no logging at all); P6 (no CI); P7 (ops/health is auth-gated data freshness, not liveness).

Flags: PARTIAL-SOURCE (the jagajalur-backend repo holds only a 1-line README; the Fastify API, DB and MAGMA integration were not submitted)
Strength: clean BFF design with a server-only API client, timeouts, zod validation, nonce CSP and real adapter and unit tests.
Weakness: backend not submitted, so the documented run path is broken; backend outages are hidden as empty gate lists or "not found"; 1.7k-line store.ts; no logging.
Confidence: medium   Not verified: the backend (MAGMA usage, auth, DB), I3/I4/I12 etc. for the API side; whether the live demo runs in demo-store or backend mode; history (shallow clone).
UNLISTED: server-only demo-store test login hard-coded at src/lib/auth/users.server.ts:16-17; unvalidated path ids forwarded into backend paths (alerts/[id]/ack/route.ts:19); the frontend's last commit is after 13 Dec (noted only).
