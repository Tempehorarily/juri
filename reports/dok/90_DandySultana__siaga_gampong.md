### Pejioh Bala (folder 90_DandySultana__siaga_gampong)
Type: git   Parts: backend (Node/Express 5/TS), mobile (React Native/Expo 58), landing (submodule pointer only)   Stack: TypeScript   Commit: 29b7ed0 2026-12-13 23:45:50 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | none | Q1,Q4,Q6 | 8 | Q1 README.md:101-114 ASCII architecture diagram; Q4 README.md:35-93 step-by-step flows (regular + elderly modes); Q6 README.md:129-155 structure map + README.md:176-182 typecheck/build/smoke test. D6 no: DEPENDENCIES.md:7-36 covers 26/26 direct runtime deps with all four fields. D9 no: SECURITY-SCAN.txt npm audit output. D8/D10/D11 checked: all commands, scripts, files, versions, port 4000, screen count 19 match. |

Flags: DOC-OUTSIDE-REPO (README.md:11-13 landing URL, YouTube video, repo link), PARTIAL-SOURCE (landing/ is a gitlink with no .gitmodules; landing page and APK not submitted)
Strength: complete README with problem, features, detailed user flows, ASCII architecture, MAGMA endpoint list, and a full 100% component list with sources and licences.
Weakness: no deployment guide, no reference for the team's own backend API (/api/summary, /api/detail ...), no limitations/troubleshooting section.
Confidence: medium   Not verified: landing/ content (not in source). Borderline: docs/SECURITY_AUDIT.md:18 says an HTTPS deploy guide is in README.md (false); not counted as D10 because README.md:154 labels docs/ an audit archive. If the juror treats docs/ as current, D10 = yes and the score is 7.
