### Voyage (folder 73_MohammadIzza__simpul)
Type: git   Parts: api (FastAPI) / web (MapLibre+nginx) / db (PostGIS) / etl (offline)   Stack: Python 3.12, FastAPI, PostGIS, NetworkX, MapLibre, Docker Compose   Commit: 2391b71 2026-12-13 23:28:44 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D9,D10,D11 | Q1,Q2,Q3,Q6 | 4 | D6 README.md:343-353 (name+licence only, 0/19 deps); D8 README.md:375,408-414 env names MAGMA_KEY/MAGMA_SECRET/DB_PASSWORD/MAGMA_MIN_INTERVAL_S vs settings.py:31-33, .env.example:16-24 (also README.md:548 pytest not in api/requirements.txt); D9 no scan result; D10 README.md:573 api/app/tests (real: api/tests), README.md:597-600 roadmap says graph/simulation/priority/MAGMA not done vs graf.py, routers/analisis.py:56,181, magma_client.py:35; D11 README.md:589 "_isi sumber yang dipakai_", README.md:632-666 USERNAME_GITHUB/LINK_LINKEDIN; Q1 README.md:118-144; Q2 README.md:427-531; Q3 docker-compose.yml + README.md:371-414; Q6 README.md:555-578 + 545-549 |

Flags: DOC-OUTSIDE-REPO (attribution links only)
Strength: Rich README with Mermaid architecture and sequence diagrams, full own-API table with example responses, MAGMA token/cache flow explained.
Weakness: README env var names do not match the code/template, stale roadmap and structure map, leftover placeholders, no versioned component list, no scan result.
Confidence: medium (Q3 borderline: production compose with documented commands but no hosting platform)   Not verified: ETL data download path (undocumented, UNLISTED); README ETL step 04 runs before api is started (UNLISTED). Plan doc "SIMPUL - Spesifikasi Analisis Data dan API.md" not checked for D10/D11; CLAUDE.md ignored.
