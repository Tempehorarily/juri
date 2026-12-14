### Kenapa Bandung? (folder 85_utsrale__SwaraBumi)
Type: git   Parts: backend (FastAPI), frontend (React + Vite)   Stack: Python 3.12 / FastAPI; React 18, Vite 5, Tailwind 4   Commit: f676c24 2026-12-13 23:53:27 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q2,Q4 | 5 | D10: README.md:39 says the backend uses pandas/numpy/scipy/statsmodels/lifelines and SQLite storage, but no backend file imports them (backend/app/stats_timeseries.py:106 TODO for lifelines KaplanMeierFitter; config.py:22 database_url unused); docs/DEPENDENCIES_AND_LICENSES.md:37 Vitest ^2.1.8 vs package.json ^3.2.4; DEMO_SCRIPT.md:8 "Vercel + Render" vs README.md:14 railway.app. D11: docs/SECURITY_AUDIT.md:34 "(isi/centang setelah deploy online selesai)". Q2: docs/API_CONTRACT.md:17-85 (+ README.md:60 /docs). Q4: docs/DEMO_SCRIPT.md:22-40 |

Flags: DOC-OUTSIDE-REPO (README.md:14-15 app/video links; DESIGN.md:11 files outside repo)
Strength: Complete component list with name/version/source/licence (100% of runtime deps), recorded pip-audit/npm audit results, clear local run steps and an own-API contract.
Weakness: README overstates the backend stack (statistics libraries and SQLite not used); no diagram, deployment guide, structure map or limitations section.
Confidence: high   Not verified: whether the railway.app host is the real deployment (no network); DESIGN.md treated as a design spec (not checked for D10/D11).
