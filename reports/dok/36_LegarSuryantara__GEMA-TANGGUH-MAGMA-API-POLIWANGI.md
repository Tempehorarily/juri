### PijarPoliwangi (folder 36_LegarSuryantara__GEMA-TANGGUH-MAGMA-API-POLIWANGI)
Type: git   Parts: FE (React/Vite PWA, root) + BE (Express 5/Knex/MySQL, backend/)   Stack: Node.js   Commit: 8597ce1 2026-12-13 21:10:04 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q2,Q3,Q6,Q7 | 8 | D10: README.md:93 "10 migrasi tabel" vs 12 files in backend/database/migrations; also backend/README.MD:38-39 "tugas berikutnya" vs auth.middleware.js:56 requireVerifiedRelawan already guarding resident.routes.js:7. Q2: README.md:135-155 + backend/README.MD:75-76; Q3: backend/README.MD:88-115, README.md:161-167; Q6: backend/README.MD:125-147 + :29-30, :151-157; Q7: backend/README.MD:117-119, :38-40 |

D1-D6, D8, D9, D11 checked: no (README.md:11-20 problem/features; install/run for both parts README.md:72-117; env templates linked; MAGMA flow README.md:14-15,108 and backend/README.MD:46-66; component table README.md:31-61 covers 23/23 runtime deps with name, version, licence, source; npm-audit-report.txt:6-10; all commands/paths/links exist). D7 HELD, Q5 DROPPED.

Flags: UNLISTED (demo login in docs README.md:126-129 and backend/README.MD:24-27; VITE_VAPID_PUBLIC_KEY documented but never read in src; backend/README.MD:154 points to the wrong README section; backend/README.MD:114 vs render.yaml APP_PORT)
Strength: Complete component table with sources and licences, own endpoint table, detailed Render/Aiven and Docker deploy guide, dependency audit report.
Weakness: A few stale statements (migration count, "next task" middleware that already exists); no diagram and no usage walkthrough.
Confidence: high   Not verified: LAPORAN_UJI_E2E.md and npm-audit-report.txt treated as dated snapshots (not D10-checked); Q1 borderline (one-line layer flow backend/README.MD:149 not counted as a diagram).
