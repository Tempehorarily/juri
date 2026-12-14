### Kiyotaka (folder 63_rafipramudia14-rgb__lingkar-aman)
Type: git   Parts: Flask backend serving static frontend (one Docker image)   Stack: Python 3.12 Flask/gunicorn, vanilla JS + Leaflet   Commit: 4440f58 2026-12-13 21:54:18 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6 | Q3,Q4 | 6 | D6: README.md:71-79 table has name/version/licence but no source column (0/2 runtime deps complete). Q3: README.md:42,54-63 production Dockerfile + docker build/run + Azure/VPS deploy notes. Q4: docs/DEMO.md:5-27 four-step flow with captioned screenshots docs/img/1..3. |

Flags: DOC-OUTSIDE-REPO (README.md:5, docs/DEMO.md:3 live app URL; not followed)
Strength: Accurate, compact README: every checked version, port, cache value, structure entry and feature claim matches the code; pip-audit result given (README.md:69).
Weakness: Component list lacks a source column; own API (/api/volcanoes, /api/location, /api/report) undocumented; no diagram, developer notes or troubleshooting.
Confidence: high   Not verified: Azure hosting (no deploy config in repo; consistent with docs); UNLISTED: .env.example:4-5 has two vars no code reads.
