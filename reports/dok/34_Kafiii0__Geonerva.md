### IsoTuruSangar (folder 34_Kafiii0__Geonerva)
Type: git   Parts: backend (FastAPI), frontend (React/Vite)   Stack: Python, TypeScript   Commit: 04a0c04 2026-12-13 23:41 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q2,Q4,Q7 | 6 | D10: README.md:104 FastAPI 0.168.0 vs backend/requirements.txt:1 ==0.115.6 (also pytest README.md:111 vs :7, pytest-asyncio README.md:112 vs :8). D11: FEATURES.md:3 links GEONERVA_PRD_v1.docx, not in source (*.docx gitignored); FEATURES.md:9 etc. use local file:///d:/ paths. Q2: FEATURES.md:8-47 own endpoints with params/response fields. Q4: README.md:26-32. Q7: README.md:121-124. |

Flags: DOC-OUTSIDE-REPO (README.md:7 demo URL)
Strength: Complete component table (11/11 direct deps with version, licence, source), concrete install/run steps for both parts, MAGMA endpoint usage and scan result stated.
Weakness: Component versions in README do not match the pinned requirements; FEATURES.md links to a gitignored PRD and to local-machine paths; no diagram, structure map or deploy guide.
Confidence: medium   Not verified: Q2 is borderline (about half of the 18 own routes listed, no /docs mention); D5 accepted from stack list plus "all MAGMA requests via backend, cached" (no explicit frontend->backend description).
