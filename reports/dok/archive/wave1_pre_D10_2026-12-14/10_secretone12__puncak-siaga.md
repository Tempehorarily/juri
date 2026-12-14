### USU Sang Puncak (folder 10_secretone12__puncak-siaga)
Type: git   Parts: backend (Express + SQLite, Docker), frontend (React + Vite, Vercel)   Stack: Node.js   Commit: 0e24a79 2026-12-13 17:14:42 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | none | Q1,Q2,Q3,Q4,Q5 | 10 (5 + 5 - 0) | README.md:34-41 (diagram), backend/API_CONTRACT.md:31-423 (own API), README.md:56,105-111 (deploy/Docker), frontend/README.md:32-38 (usage flow), README.md:9,47-49 (MAGMA compliance) |

Mistakes checked: D1 no (README.md:1-30), D2 no (README.md:60-111, both parts), D3 no (README.md:63,73-76,97 + both .env.example), D4 no (README.md:43-49), D5 no (README.md:32-56), D6 no (README.md:117-146, 21/21 runtime deps with all 4 fields), D7 HELD, D8 no (all commands/scripts/paths/endpoints exist), D9 no (README.md:166-171 npm audit 0 vulnerabilities).
Practices not earned: Q6 (no structure map), Q7 (no limitations/troubleshooting section).

Flags: DOC-OUTSIDE-REPO (live demo/repo/Natural Earth links only, record only)
UNLISTED: port inconsistency (README 3001 vs default 3000 vs Dockerfile 7860); API_CONTRACT.md:4 production URL placeholder mentions Render; HF Spaces front matter in backend/README.md.
Strength: complete README with SBOM covering every runtime dependency, npm audit result, ASCII architecture diagram and an 8-endpoint API contract that matches the routes.
Weakness: no project structure map or troubleshooting section; port numbers inconsistent across docs.
Confidence: high   Not verified: whether the commands actually run (static review only); screenshot images not opened (D9 text is in README).
