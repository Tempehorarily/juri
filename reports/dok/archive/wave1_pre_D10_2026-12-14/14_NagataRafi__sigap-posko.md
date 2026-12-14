### Sigap-Posko (folder 14_NagataRafi__sigap-posko)
Type: git   Parts: server (FastAPI + PostGIS), app (Flutter Android/iOS/Web)   Stack: Python 3.12, FastAPI, PostgreSQL/PostGIS, Docker Compose, Flutter   Commit: 7baeb95 2026-12-13 14:12:30 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | none | Q1,Q2,Q3,Q4,Q5,Q6,Q7 | 10 (5 + 5 - 0) | D1 docs/SUBMISSION.md:117-139; D2 README.md:46-102, app/README.md:15-25; D3 .env.example + README.md:48-51; D4 docs/ARCHITECTURE.md:35-55; D5 ARCHITECTURE.md:31-44; D6 docs/COMPONENTS.md:11-31,74-88 (28/28 deps, 100%); D8 all commands/paths/vars checked exist; D9 SUBMISSION.md:219 OSV-Scanner "pass"; Q1 ARCHITECTURE.md:33-44 Mermaid; Q2 README.md:106-128 + docs/api/openapi.yaml; Q3 docs/RELEASE.md:172-186 + SUBMISSION.md:189-193; Q4 docs/TEST_PLAN.md:228-240; Q5 ARCHITECTURE.md:50-61 + SUBMISSION.md:119; Q6 README.md:11-42,70-80,132-136; Q7 SUBMISSION.md:225-232 |

Flags: none
UNLISTED: README.md:5 status line stale ("skeleton", no real MAGMA calls); README.md:113 register roles contradict ARCHITECTURE.md:69; docs/design/ in tree (README.md:33) not in repo; TODO items left in SUBMISSION.md:147-150,221.
Strength: Full set: architecture diagram, OpenAPI contract, complete component list with licences, MAGMA compliance notes, release/deploy guide and known limitations.
Weakness: Docs are partly stale (README still describes a skeleton) and the server dependency-scan result and MAGMA endpoint list are left as TODO.
Confidence: high (Q4 borderline: step-by-step flows come from the manual test plan; even without it P stays capped at 5)
Not verified: whether docs/design/ was intentionally excluded; nothing run (static review).
