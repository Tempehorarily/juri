### Spectra (folder 92_Yvetial__Kaldera)
Type: git   Parts: backend (Flask) + frontend (React/Vite PWA)   Stack: Python/Flask/SQLAlchemy/scikit-learn + React 19/Vite 8/TS/MapLibre   Commit: 55d1aa6 2026-12-13 23:52:43 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8,D10,D11 | Q2,Q3,Q6,Q7 | 6 | D8 docs/OPERATIONS.md:33 `pip install -r backend/requirements.txt` (no such file; it is at root, README.md:191). D10 frontend/README.md:62 "offline package does not yet bundle corridor tiles" vs frontend/src/offline/package-manager.ts:30-61,155 and README.md:868; frontend/README.md:63 "no per-point elevation" vs backend/app/cli.py:180-186,303. D11 backend/README.md:202 `[KONFIRMASI]`; backend/README.md:204 refers to `APIdocs.md`, which is gitignored (.gitignore:3) and missing. Q2 backend/README.md:83-103, docs/ACCOUNT_SYNC.md:140-148. Q3 README.md:541-687. Q6 README.md:805-837 + 486-511. Q7 README.md:691-801. |

D1-D6, D9: no. The README covers the problem, features, MAGMA use (README.md:64-96), stack and flow, install/run for both parts, and a full env table. D6: docs/LICENSES_AND_DEPS.md covers 45/45 direct runtime deps with name, version, source and licence. D9: pip-audit and npm audit results at README.md:1018-1044. D7 held.
Flags: DOC-OUTSIDE-REPO (repo/demo URLs only, README.md:100-101)
Unlisted: `cd kaldera` folder typo (README.md:185); demo login in docs (README.md:274, backend/README.md:16: a local seed-demo account); .env.example:36 ships MAGMA_MODE=demo, which the code rejects (the README warns about it); README and LICENSES_AND_DEPS list different versions for 4 packages; backend/README.md:165-166 flask command has no --app.
Strength: very thorough README with run, config, CLI, test, production (nginx/systemd) and troubleshooting sections, plus a complete component list with sources.
Weakness: secondary docs are out of date: the frontend README limits are contradicted by the code, OPERATIONS points to a missing requirements path, and backend README has a placeholder and a reference to a gitignored file.
Confidence: high   Not verified: whether the listed tested versions were really installed (static only); docs/FRONTEND_ACCEPTANCE.md treated as a verification record and not checked for D10/D11.
