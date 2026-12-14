### yang penting makan (folder 15_nafisfhkr__ternak-siaga)
Type: git   Parts: BE (FastAPI + PostgreSQL) + FE (Next.js, client-side)   Stack: Python 3.11 FastAPI/SQLAlchemy/Alembic/httpx/pydantic-settings; Next.js 15, React 19, Leaflet + OSM   Commit: 9a7c887 2026-12-13 19:14:59 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S3,S4 | 9 | S1: docker-compose.yml:2-35 starts db (postgres:16 + volume) and backend; the Next.js FE has no own server code. S2: Alembic migrations backend/alembic/versions/0001_foundation.py:23-235 create all 12 app tables (+0002, 0003). S3: pydantic BaseSettings validators raise at startup, backend/app/config.py:49,51,58,78 (LIVE mode without MAGMA credentials stops with a message), loaded by backend/app/main.py:14. S4: only backend/app/services/magma_transport.py:19,86-90,143 talks to vsi.esdm.go.id; adapter, location and token manager call it with paths. K1 no (all data in Postgres, models.py:37-232). K2 no (models + migrations). K3 no (mock snapshot has status_level null, labelled "SIMULASI", backend/fixtures/magma_mock.json:7,15). K4 no (CPD dup_pct=0.1). K5 N/A (OSM tiles, no proprietary runtime SDK). |

Flags: none (no proprietary components)
Strength: production-minded backend: Postgres with Alembic migrations, compose stack, startup config validation and one guarded MAGMA transport module.
Weakness: CI only tests and builds (no artefact/deploy step), no Dependabot/Renovate, no monitoring beyond /health.
Confidence: high   Not verified: runtime behaviour (static review); actual Vercel/Railway deploy settings (README only, no deploy config for the FE); S1 depends on treating the Next.js FE as not server-side.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **9** (M: -; P: S1,S2,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
