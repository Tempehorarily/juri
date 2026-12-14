### The Blackest Anomaly V2 (folder 28_Aryadph__SEGARANAV)
Type: git   Parts: backend (FastAPI, Vercel) / frontend (static Leaflet) / mobile (.NET 8 MAUI WebView)   Stack: Python, JS, C#   Commit: 593eb57 2026-12-13 14:23:33 +0000
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8,D10 | none | 3 | D8: README.md:116-119 says to copy .env.example, which names MAGMA_API_URL (.env.example:1) and USE_MOCK_DATA (.env.example:4); no code reads them (backend/main.py:16 reads MAGMA_BASE_URL). D10: README.md:63-65 Uvicorn 0.32.x / Shapely 2.0.x / HTTPX 0.27.x vs backend/requirements.txt:2,5,3 ==0.34.0 / >=2.1.0 / ==0.28.1 |

Checked as no: D1 (README.md:1-51), D2 (README.md:133-169, all three parts), D3 (README.md:127-128 names the required MAGMA_APP_ID/SECRET_KEY), D4 (README.md:37), D5 (README.md:17,59-69), D6 (README.md:59-69, 5 of 8 direct deps with all four fields), D9 (README.md:176 pip-audit, 0 vulnerabilities), D11 (none found).
Practices not met: Q1 no diagram; Q2 own endpoints (backend/main.py:206-366) not documented; Q3 "on Vercel" only; Q4 feature list only; Q6 structure map (README.md:75-97) but no developer note; Q7 no limitations section.

Flags: DOC-OUTSIDE-REPO (README.md:17,18,19,100: live app, video, releases)
UNLISTED: frontend/script.js:1 hard-codes the Vercel API, so a local frontend does not use the local backend; Markdown link syntax inside code blocks (README.md:109,126; .env.example:1); Windows-only venv activation (README.md:140).
Strength: clear description, run/build commands for all three parts, a component table with version/source/licence, and a pip-audit result.   Weakness: no diagram, API reference, deploy guide, usage guide or limitations; three component versions and the env template do not match the code.
Confidence: medium   Not verified: whether the env template counts as an instruction for D8 (borderline: the README itself names the correct variables); the GitHub Releases APK (outside the repo).
