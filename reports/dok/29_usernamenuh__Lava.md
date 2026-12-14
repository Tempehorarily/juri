### Do'a Ibu Luar Biasa (folder 29_usernamenuh__Lava)
Type: git   Parts: backend (FastAPI), frontend (React/Vite/Nginx), docker-compose (Postgres, Evolution API)   Stack: Python 3.11, TypeScript   Commit: 8ba55cd 2026-12-13 22:28:10 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q2,Q3,Q4,Q6,Q7 | 9 (5 + 5 - 1) | D10: backend/README.md:152 says `PUT .../status`, but the route is `PUT /documents/{doc_id}/toggle` (backend/routes/v1/admin.py:692); README.md:309 (159/13 tests) contradicts docs/SECURITY.md:235-236 (157/12; source has 13 frontend cases). Q1 docs/Alur Sistem Keseluruhan.png; Q2 backend/README.md:131-167; Q3 docs/DEPLOY_RAILWAY.md; Q4 docs/USER_GUIDE.md; Q6 backend/README.md:86-96 + :171-175; Q7 docs/CARA_MENJALANKAN.md:131-137 |

Flags: DOC-OUTSIDE-REPO (Google Drive videos and Google Docs project plan/PRD/testing, README.md:16-17,24,36,113,251,346)
Strength: Very complete docs: run guide, Railway deploy guide, a component inventory CSV covering 100% of direct dependencies with version, source and licence, scan results, user guide with screenshots, and troubleshooting.
Weakness: Small accuracy slips: one wrong endpoint path, and test counts that differ between README and SECURITY.md.
Confidence: high   Not verified: the backend parametrized test count (159 vs 157); the content of the pitch-deck PDF (not needed for any item).
