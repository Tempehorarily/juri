### penyelamat bumi (folder 71_Muhammad-Haikal-MH__penyelamat-bumi)
Type: git   Parts: backend (FastAPI + PostgreSQL/PostGIS), frontend (Next.js, optional static export), docker/postgres (DB image), ai/ (hand-run scripts), tts/ (local Piper, optional)   Stack: Python, TypeScript, MapLibre, three.js   Commit: c24e517 2026-12-13 23:32:59 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | none | 5 | K1 N/A: no user data kept; DB holds token/cache/quota/MAGMA archive/OSM network (backend/magma_state.py:53-74, backend/routing/risk_store.py:17-66); POST handlers stateless (routing/service.py:19-27, routing/risk_service.py:182-184). K2 no: CREATE TABLE for every queried table (magma_state.py:53-74, risk_store.py:19-66, ai/collect_magma_var.py:26-36). K3 no: demo volcano levels in frontend/src/data/mockGeohazard.ts:110 are unused (useDisasterQueries.ts:34 has no caller, UnifiedSidePanel.tsx:168 unused); map uses live ga_status (SuaraBumiMap.tsx:617-619). K4 no: CPD dup_pct=0.0. K5 N/A: no proprietary runtime component. S1-S7 no: no compose, no migrations (schema from code), validation only lazy in get_transport (magma_service.py:57-62), MAGMA calls spread over magma_transport/auth/cap/public.py, no CI, no dependency bot, no monitoring. |

Flags: none (no proprietary runtime component; OSM/OpenFreeMap tiles, Nominatim, Open-Meteo, BMKG, USGS, Google Fonts only)
Strength: No duplication, schema in code for every table, live MAGMA status on the map with mock data left unused, no proprietary dependency.
Weakness: No operational practices: no compose, versioned migrations, startup config check, CI pipeline, dependency bot or monitoring; MAGMA client split over four sibling files.
Confidence: medium   Not verified: deploy target (no deploy config in repo). S4 is a judgement: the magma_*.py file group shares config and quota but is not one file/class/folder; if Toni accepts a prefix-named file group, S4 yes and score 6. Note BORDERLINE-S2-SINGLE (schema run from code). seismic_daily is created only by the hand-run ai/collect_magma_var.py (UNLISTED note).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
