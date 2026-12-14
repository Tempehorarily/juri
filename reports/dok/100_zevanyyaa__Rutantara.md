### Katanya Jago (folder 100_zevanyyaa__Rutantara)
Type: git   Parts: backend (FastAPI) + static frontend served by backend   Stack: Python 3.11 FastAPI/SQLAlchemy, HTML/JS Leaflet, Tailwind   Commit: a0744dc 2026-12-14 00:12:28 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D9,D10 | Q1,Q2,Q3,Q4,Q6,Q7 | 6 (5 + 5 - 4) | D6: no component list (README.md:65-73 names only; 0/33 deps). D8: docs/operasional/runbook-insiden.md:30 `purge --lokasi --semua` but backend/app/cli/purge.py:36-38 has no --lokasi (also docs/ROUTING_LOCAL.md:29 patch zip absent). D9: no scan result (SECURITY.md:20 claim only). D10: docs/panduan/user.md:16 straight-line fallback vs backend/app/services/routing.py:126-137, frontend/user/js/routing.js:116, docs/adr/0006-routing-fallback.md:9. Q1 docs/GEOHAZARD_V3.md:86-94; Q2 docs/api/README.md:8-42; Q3 README.md:245-334; Q4 docs/panduan/user.md:3-28; Q6 README.md:379-405 + CONTRIBUTING.md:20-32; Q7 docs/operasional/runbook-insiden.md:3-19 |

Flags: UNLISTED (demo login in docs README.md:155-160; stale generated openapi.json; patch-ZIP upgrade notes)
Strength: very complete doc set: README with install, config, MAGMA, production (PM2), CLI, tests, structure; API, architecture, user/officer/admin guides, runbooks, ADRs.
Weakness: no component list or scan result; some docs lag the code (straight-line routing fallback, a non-existent purge flag).
Confidence: high   Not verified: commands not run (static review); patch-era test counts in ROUTING_LOCAL.md / GEOHAZARD_V4_1.md treated as dated records.
