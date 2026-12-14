### tunggu deadline aja (folder 80_ZakiLearn__lorek)
Type: git   Parts: BE (FastAPI, Vercel function) + FE (React/Vite/Leaflet, Vercel static) + hand-run scripts   Stack: Python, TypeScript   Commit: 228547e 2026-12-13 23:40:51 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | none | 5 | K1 no: admin data in Postgres (api/routers/admin_evacuation.py:59-60). K2 no: ORM models api/models/db_models.py:22-106 + scripts/init_db.py:23. K3 no: status literals only in mock fixture used when USE_MOCK_MAGMA=true (api/adapters/magma_adapter.py:319-320). K4 no: CPD dup_pct=0.5. K5 N/A: no proprietary runtime component (Leaflet+OSM, Postgres URL). S1-S7 no: no compose, no migrations, settings all defaulted (api/core/config.py:16-24), MAGMA call also in scripts/fetch_krb.py:81, CI builds without upload/deploy, no dependabot, no monitoring. |

Flags: none (no proprietary families)
Strength: Clean, isolated MAGMA adapter with DB-backed token/cache; all user data in Postgres with ORM models; low duplication (0.5%).
Weakness: No delivery practices: no migrations, no startup config validation, no compose, no deploy/dependency-update/monitoring automation.
Confidence: high   Not verified: whether the deployed DB matches the ORM models (create_all is hand-run). Notes: BORDERLINE-S4-SCRIPT (only outside MAGMA call is hand-run scripts/fetch_krb.py:81), BORDERLINE-S2-SINGLE (single hand-run create_all).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, S4:no>yes.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
