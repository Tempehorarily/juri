### MAGMA-GUARD (folder 87_etdpremium__team-magma-guard)
Type: git   Parts: apps/server (BE) + apps/web (FE, served by BE) + packages/shared   Stack: Node 22, TypeScript, Hono, React 19/Vite, SQLite   Commit: 56ebf9e 2026-12-13 23:05:17 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8,D10 | Q1,Q2,Q3,Q4,Q6,Q7 | 8 (5 + 5 - 2) | D8: README.md:315 `npm run backfill` (no such script in apps/server/package.json or root package.json). D10: README.md:240-241 structure map lists data/magma-replay/ and docs/, neither in the repo (data/ gitignored). Q1 README.md:53-63; Q2 README.md:257-278; Q3 DEPLOYMENT.md:3-31; Q4 README.md:324-337; Q6 README.md:236-242 + :313; Q7 README.md:342-350 |

Flags: UNLISTED (admin demo password published at README.md:131 and :340, value not copied), PARTIAL-SOURCE (replay snapshots data/magma-replay recommended in DEPLOYMENT.md:39-43 not submitted)
Strength: Complete README covering every required item, 100% component list with source and licence, accurate own-API table, troubleshooting and deploy guide.
Weakness: One documented script does not exist and the structure map lists folders (replay data, audit report) that were not submitted.
Confidence: high   Not verified: whether the build actually works (static review only); MAGMA snapshot contents.
