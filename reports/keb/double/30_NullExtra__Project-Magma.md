### Innama Syududu (folder 30_NullExtra__Project-Magma)
Type: git   Parts: backend (FastAPI + SQLite), frontend (React/Vite PWA + Leaflet)   Stack: Python, JavaScript   Commit: c950c70 2026-12-13 17:37:51 +0700
Aspect: Keberlanjutan (independent double scoring)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1,K3 | S3,S4 | 5 | see below |

- K1 yes: family-forum citizen reports are inserted into a local SQLite file (family_forum/router.py:39-45 -> family_forum/service.py:335; core/database.py:14; core/config.py:58-67). The live backend target is Render free with no disk (render.yaml:2,5; frontend/.env.example:2 points to onrender.com). The other in-repo paths (Vercel function with /tmp, Dockerfile) are also ephemeral.
- K2 no: CREATE TABLE IF NOT EXISTS for all queried tables (core/database.py:36-87).
- K3 yes: backend/snapshots/magma_dashboard_sample.json:5 volcano level counts are returned in live mode when the MAGMA fetch fails with no stale cache, or on a token error (magma/service.py:276-286, core/cache_manager.py:137-141). They are labelled only in the X-Data-Source header (magma/router.py:18-19), which the frontend never reads. The Beranda strip shows them as "Ringkasan status gunung api resmi PVMBG Indonesia." (VolcanoStatusStrip.jsx:134-157, volcano_status_service.js:88-92).
- K4 no: CPD dup_pct 0.0 (102 files, 18590 lines; the JS lexer skipped 1 file).
- K5 N/A: no proprietary runtime component (OSM basemap, MAGMA WMS, Open-Meteo/Nominatim/Overpass/OSRM; Firebase is hosting only).
- S1 no: no compose file, only a single Dockerfile. S2 no: one schema script run at start (BORDERLINE-S2-SINGLE).
- S3 yes: pydantic BaseSettings with typed int fields (config.py:14-44), built at app import (main.py:32-38), so a bad value stops startup (R8/Q-E). BORDERLINE-S3-TYPED.
- S4 yes: all MAGMA API calls are in modules/magma/service.py:143-176, plus the MAGMA login in core/token_vault.py:202-203, which only the magma service imports (R4). family_forum and fact_check call fetch_magma_resource. The frontend uses only the public WMS (R3).
- S5 no (no CI). S6 no (no dependabot/renovate). S7 no (no metrics/tracing/error tracking).

Flags: none (no proprietary families)
Strength: one clean MAGMA client module with a persistent token/cache layer and typed settings checked at startup.
Weakness: user forum reports are stored in SQLite on an ephemeral free/serverless target, and snapshot volcano levels can appear on the home screen without a label when MAGMA is unreachable.
Confidence: medium   Not verified: which of the three backend deploy paths is actually live (all are ephemeral, so K1 does not depend on it); S4 rests on reading token_vault.py as part of the MAGMA client (Q-A borderline).
