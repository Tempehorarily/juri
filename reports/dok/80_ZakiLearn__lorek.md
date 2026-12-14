### tunggu deadline aja (folder 80_ZakiLearn__lorek)
Type: git   Parts: api (FastAPI) + frontend (React/Vite/Leaflet) + scripts (offline)   Stack: Python, TypeScript   Commit: 228547e 2026-12-13 23:40:51 +0700
Aspect: Dokumentasi   Row: 80 (live 79)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q1,Q2,Q4,Q6 | 7 | D10: docs/ARCHITECTURE.md:59 "±8.500+ desa" vs README.md:116 "1.306 desa" and data/desa_jateng_diy.geojson (1306 features). D11: CONTRIBUTING.md:19 link to ARCHITECTURE.md (root, missing), :22 ../.env.example and :33 ../README.md (outside repo). Q1 docs/ARCHITECTURE.md:263-278; Q2 docs/ARCHITECTURE.md:105-257; Q4 docs/USERFLOW_AND_PAGES.md:11-105; Q6 README.md:33-41 + README.md:79, CONTRIBUTING.md:15 |

Checked and fine: D1 README.md:1-27; D2 README.md:46-68; D3 README.md:49-50 + .env.example vs api/core/config.py:16-26; D4 docs/ARCHITECTURE.md:261-282; D5 README.md:31-42, ARCHITECTURE.md:7-50; D6 README.md:84-110 (13/15 runtime deps complete, 87%); D8 all commands/paths exist; D9 README.md:76-77 (pip-audit, npm audit). D7 HELD, Q5 DROPPED.
Not earned: Q3 (no deploy guide; only a checklist line in docs/PLANNING.md:84), Q7 (no limitations/troubleshooting section).

Flags: DOC-OUTSIDE-REPO (demo URL, OSM, Postman MAGMA docs; not opened)
Strength: Thorough README with run steps, env template, full component table with sources/licences, scan results; detailed internal API contract with examples.
Weakness: Docs disagree on the village count; CONTRIBUTING.md links are written as if it lived in docs/ and are broken.
Confidence: medium   Not verified: whether docs/ARCHITECTURE.md should count as a pre-build design spec (it says it is derived from the PRD; if so, D10 would drop and the score would be 8); outside links.
