### Katanya Jago (folder 100_zevanyyaa__Rutantara)
Type: git   Parts: backend (FastAPI) + static frontend served by backend   Stack: Python 3.11+ FastAPI/SQLAlchemy, vanilla JS + Leaflet, Tailwind   Commit: a0744dc 2026-12-14 00:12:28 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D9,D10 | Q1,Q2,Q3,Q4,Q6,Q7 | 6 | D6: no component list with version/source/licence, 0/32 deps (backend/pyproject.toml:13-45); D8: docs/operasional/runbook-insiden.md:30 `purge --lokasi` but backend/app/cli/purge.py:36-38 has no --lokasi; D9: no scan result (SECURITY.md:20 only mentions CI scan); D10: docs/panduan/user.md:16 straight-line fallback vs frontend/user/js/routing.js:116, engine.py:138, docs/adr/0006-routing-fallback.md:9 |

Practices: Q1 docs/GEOHAZARD_V3.md:86-94 (ASCII flow diagram); Q2 docs/api/README.md:8-42 + docs/api/openapi.json; Q3 README.md:245-334 (PM2 production guide); Q4 docs/panduan/user.md:3-20, petugas.md:15-18; Q6 README.md:379-405 + README.md:365-372, CONTRIBUTING.md:20-32; Q7 docs/GEOHAZARD_V4.md:64-72, docs/operasional/runbook-insiden.md:3-19. P = 6, capped at 5.

Flags: DOC-OUTSIDE-REPO (README.md:248, CHANGELOG.md:12, GEOHAZARD_V3.md:8, ROUTING_LOCAL.md:91), UNLISTED (README.md:157-160 demo login in docs; patch-ZIP install notes for files not in source)
Strength: very complete docs set: README with install/config/production/CLI/tests/structure, API reference, user/officer/admin guides, ADRs, runbooks.
Weakness: no dependency list with licences or scan result; some older docs (user guide, ADR index, V4.1 note, runbook) contradict the current code.
Confidence: high   Not verified: whether docs/api/openapi.json matches the current routes in full; test counts in run-record notes (ROUTING_LOCAL.md:89, GEOHAZARD_V4_1.md:26) not counted.
