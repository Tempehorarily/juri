### IsoTuruSangar (folder 34_Kafiii0__Geonerva)
Type: git   Parts: backend (FastAPI + SQLite), frontend (React/Vite + MapLibre)   Stack: Python, TypeScript   Commit: 04a0c04 2026-12-13 23:41:02 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1 | - | 4 | K1: POST /api/scenarios (backend/app/api/routes.py:229-244) writes user scenarios to SQLite (backend/app/services/nerva_shadow.py:49-60) at /tmp/geonerva.db on Vercel (backend/app/config.py:36-42; vercel.json:13-17 serverless fastapi). |

- K2 no: schema in backend/app/storage/database.py:23-72. K3 no: only fallback counts LandingPage.tsx:121-122, replaced by MAGMA fetch. K4 no: dup_pct 0.6. K5 no: Esri tiles have OSM switcher (MerapiMap.tsx:152-181, 854-863) and README.md:119 names OSM.
- S1 no compose; S2 no migrations (BORDERLINE-S2-SINGLE); S3 all settings defaulted (config.py:8-45); S4 no: magma_hub.py:104-116 calls MAGMA outside magma_client.py; S5/S6/S7 none.

Flags: PROPRIETARY (Esri/ArcGIS tiles, not counted: OSM alternative wired)
Strength: clean service layout, low duplication, open basemap alternative wired and named.
Weakness: user scenarios saved in an ephemeral SQLite file on serverless; no compose, migrations, CI or startup config check.
Confidence: medium   Not verified: whether the scenarios API is used in practice (frontend does not call it); Vercel /tmp behaviour per instance taken from platform design.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, S4:no>yes, K3:no>yes.
- Score now: **5** (M: K1,K3; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
