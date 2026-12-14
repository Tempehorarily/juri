### Voyage (folder 73_MohammadIzza__simpul)
Type: git   Parts: api (FastAPI) + web (static MapLibre via nginx) + PostGIS db + offline ETL   Stack: Python, JS, PostgreSQL/PostGIS, Docker compose   Commit: 2391b71 2026-12-13 23:28:44 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S4,S5 | 8 | S1 docker-compose.yml:7-124 (db, api, web; etl profile); S4 api/app/magma_client.py:242-275 sole MAGMA call path; S5 .github/workflows/ci.yml:42-43 docker build of API image |

No mistakes: K1 no (data in PostgreSQL on named volume, docker-compose.yml:19-20,130-131); K2 no (db/init/001_schema.sql:18-209 defines all tables used); K3 no (status comes from MAGMA sync into DB, api/app/routers/gunung_api.py:43-58); K4 no (CPD dup_pct 0.0, Python only: web/main.js skipped by the lexer); K5 N/A (no proprietary component: MapLibre + self-hosted PMTiles).
Not earned: S2 (single init schema, BORDERLINE-S2-SINGLE), S3 (all settings have defaults, api/app/settings.py:11-46), S6 (no dependabot/renovate), S7 (logging and health only).

Flags: none (no proprietary families)
Strength: fully self-hosted open stack with one-command compose and a single allowlisted MAGMA client.   Weakness: no versioned migrations and no startup config validation.
Confidence: high   Not verified: web/main.js duplication (CPD lexer skipped it); S5 rests on a CI image build that is not pushed (deploy is a host-side systemd timer script).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes.
- Score now: **9** (M: -; P: S1,S3,S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
