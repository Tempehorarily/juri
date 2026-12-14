### Innama Syududu (folder 30_NullExtra__Project-Magma)
Type: git   Parts: backend (FastAPI), frontend (React/Vite PWA)   Stack: Python 3.12 FastAPI + SQLite; React 18 + Vite + Leaflet   Commit: c950c70 2026-12-13 17:37:51 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D2,D9,D10 | Q1,Q2,Q6 | 5 | D2: README.md:90-98 and CONTRIBUTING.md:7-35 give no pip install/uvicorn/npm install/npm run command for either part. D9: no vulnerability-scan result anywhere (OPEN_SOURCE_AUDIT.md is licence-only). D10: CONTRACTS.md:94,97 detail endpoints /api/magma/volcanoes/{ga_code} and /press-releases/{route} have no route; CONTRACTS.md:98-99 /api/magma/visual,/helicorder vs magma/router.py:149,173 /magma/volcano/*; README.md:40 "Proxy 44 endpoint" vs ~15 MAGMA paths called. Q1: ARCHITECTURE.md:13-59 Mermaid. Q2: CONTRACTS.md:25-220. Q6: README.md:34-75 + CODING_STANDARDS.md:7-19,36-38. |

Score: 5 + min(3,5) - 3 = 5.

Flags: DOC-OUTSIDE-REPO (reference links only: Postman MAGMA docs API_SPEC.md:3, licence URLs)
Strength: Rich architecture docs (two Mermaid diagrams), own API contract with example payloads, and a licence audit table covering 79% of direct runtime deps with all four fields.
Weakness: No way for a third party to install and run the app from the docs (no install/run commands), no dependency scan, and the API contract/README overstate what the backend implements.
Confidence: medium (D10 relies on treating CONTRACTS.md as a current reference rather than a pre-build contract; Q4 borderline on PRD video script, judged no)
Not verified: branch names in CONTRIBUTING (shallow clone); outside links not opened.
