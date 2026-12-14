### Scott Pilgrim vs. My GPA (folder 38_fadhilr2__magma_api_hack)
Type: git   Parts: backend (FastAPI) + frontend (React console, served by backend)   Stack: Python 3.12/uv, React 19/TS/Vite, Docker on Railway   Commit: c1e0605 2026-12-13 20:58:26 +0700
Aspect: Dokumentasi
Row: 38 (live 37)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q2,Q3,Q4,Q6,Q7 | 9 (5 + 5 - 1) | D10: backend/docs/feature-map.md:59-61 says C6 stale-cache flag, C7 licence list, C8 validation/HTTPS "Not started", contradicted by backend/app/magma/client.py:130-135, docs/DEPENDENCIES.md, backend/app/security_headers.py:10-14, README.md:103,203-205. Q1 README.md:51-56; Q2 backend/plans/how-to-run.md:39-70 (+ /docs at :18); Q3 how-to-run.md:162-187, README.md:177-182; Q4 README.md:191-198; Q6 backend/docs/backend_architecture.md:52-95 + README.md:184-189; Q7 README.md:260 |

Checked and fine: D1 (README.md:1-72), D2 (README.md:134-179 per part), D3 (backend/.env.example lists every config.py setting; README.md:142-157), D4 (README.md:74-107, 19 endpoints all found in the named modules), D5 (README.md:121-130, 51-56), D6 (docs/DEPENDENCIES.md: 17/17 direct runtime deps with name, version, PyPI/npm source, licence = 100%), D8 (all commands, scripts, subcommands and paths exist), D9 (docs/SECURITY-SCAN.md: pip-audit + npm audit, 0 vulns), D11 (no placeholders; all relative links resolve). README versions, Python/Node runtime, ports 8000/5173, 254-test count, rate limits, headers and Railway hosting all match the source.

Flags: DOC-OUTSIDE-REPO (README.md:7 Google Drive "video and documentation")
UNLISTED: backend/plans/how-to-run.md:6 cd into the developer's local Windows path; README.md:193 / how-to-run.md:31 passwordless demo login always on by design (no credential value published).
Strength: very complete and accurate README (problem, 19-endpoint MAGMA table, setup per part, Docker/Railway, scan results, full component list with sources and licences).
Weakness: a stale internal progress tracker (feature-map.md) still says several finished constraints are "Not started".
Confidence: medium (D10 rests only on feature-map.md; it is a tracker meant to be kept current, not a labelled plan, but if Toni treats it as a planning artefact D10 -> no and the score is 10).
Not verified: exact test count (254) without running pytest (static count of functions + parametrize cases is consistent); plan docs (backend_architecture.md, description.md, *-phases.md, plans/phase-*.md) not checked for D10/D11 per the plan rule; .drawio diagrams not rendered.
