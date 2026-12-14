### WASKITA (folder 91_dapa20__waskita-magma-hack-2026)
Type: git   Parts: backend (FastAPI) + api (Vercel entry) + frontend (React/Vite)   Stack: Python, PostgreSQL/PostGIS, React   Commit: eb5624f 2026-12-13 19:53:29 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q2,Q6,Q7 | 8 | D10: README.md:139 route `/` = Ringkasan vs frontend/src/App.jsx:173-174 (`/` Landing, `/ringkasan` Ringkasan; docs/testing.md:65-66 agrees with code); also components.md:28 NumPy 2.2.6 vs requirements.txt:7 numpy<2, testing.md:14 "50 test" vs 51, README.md:17 vs 244-247 deploy status. Q1 docs/architecture.md:7-39; Q2 README.md:146-161; Q6 README.md:25-68 + docs/testing.md:7-12; Q7 docs/methods-dtw.md:34-39 |

Flags: DOC-OUTSIDE-REPO (README.md:19, docs/architecture.md:48, docs/methods-spatial.md:9)
Strength: full doc set: architecture, MAGMA usage, complete component list with licences (100% coverage), pip-audit/npm audit result, endpoint table, methods and limits.
Weakness: some claims are stale (home route, NumPy version, test count, deploy status); no deployment guide or step-by-step usage guide; Windows-only commands with a personal path.
Confidence: high   Not verified: nothing run (static); progres.md (plan) and anti-slop audit (phase record) not checked for D10/D11.
UNLISTED: README.md:82 personal path; garbled escape characters README.md:225, 229-230, api-usage.md:53; "no proprietary service" claim vs embedded Google Earth Engine; root Dockerfile port 7860 undocumented.
