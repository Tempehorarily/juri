### Katanya Jago (folder 100_zevanyyaa__Rutantara)
Type: git   Parts: backend (FastAPI api/scheduler/worker/realtime), frontend (static HTML/JS, nginx)   Stack: Python 3.11 FastAPI, SQLAlchemy/Alembic, Postgres/PostGIS, Redis, Leaflet   Commit: a0744dc 2026-12-14 00:12:28 +0700
Aspect: Keberlanjutan (row 100, live row 99)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S4,S7 | 9 (5 + 4 - 0) | S1 infra/compose/docker-compose.yml:5,27,42,55,81,98 (api, scheduler, worker, realtime, postgis, redis); S2 backend/migrations/versions/908a846da5ac_initial_schema.py + c2a7d1e9f4b6_keluarga_workspace.py:12-13,19,41,77 (all 29 model tables); S4 backend/app/domain/geohazard/service.py:61-63,136-163 (GeoService.request is the only MAGMA HTTP call point; magma_sync.py:37,52,89 goes through it); S7 backend/app/utils/metrics.py:6-24 + api/v1/public/health.py:53-63 (Prometheus /metrics, used in tasks/realtime_poll.py:25-27) |

Mistakes checked:
- K1 no: user data goes to the DB through SQLAlchemy repositories (repositories/user.py:22,39); compose uses Postgres with the `pgdata` volume (docker-compose.yml:11,88). The local magma.sqlite3 holds public MAGMA data, and the other in-memory stores are caches.
- K2 no: Alembic migrations create all 29 model tables.
- K3 no: no hard-coded volcano status values. Volcano activity comes from the MAGMA payload (normalize.py:323-329).
- K4 no: CPD dup_pct = 0.5 (< 2%). The top duplications are small blocks of the team's own code.
- K5 N/A: no proprietary runtime component. Push uses standard VAPID (pywebpush), email uses SMTP with a configurable host, maps use OSM tiles, and routing uses self-hosted OSRM. Google Maps appears only as plain user links (keluarga.js:202-203).

Practices not earned: S3 (all settings have defaults; the only validator checks the jwt_algorithm value, settings.py:228-234), S5 (deploy workflows only `echo` placeholders, deploy-prod.yml:15,17; ci.yml only lints, tests and builds CSS without uploading an artefact), S6 (no Dependabot or Renovate config).

Flags: none (no proprietary families). UNLISTED: the deploy-prod/deploy-staging workflows are echo-only placeholders.
Strength: a full compose stack (API, scheduler, worker, realtime, Postgres, Redis) with versioned Alembic migrations, one MAGMA client and Prometheus metrics.   Weakness: no startup config validation, and the CI/CD deploy pipeline is only a placeholder.
Confidence: high   Not verified: whether the compose stack actually starts (static review only); JS in inline HTML scripts is outside the CPD measure (5 ecmascript files skipped by CPD).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes.
- Score now: **10** (M: -; P: S1,S2,S3,S4,S7). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
