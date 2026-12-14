### Sigap-Posko (folder 14_NagataRafi__sigap-posko)
Type: git   Parts: BE (server, FastAPI) + FE (app, Flutter web/Android/iOS)   Stack: Python 3.12 FastAPI/SQLAlchemy/Alembic + PostGIS; Flutter   Commit: 7baeb95 2026-12-13 14:12:30 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S4,S5 | 9 | S1 docker-compose.yml:1-55 (db postgis + server); S2 server/migrations/versions/0001_initial_schema.py:67, 0002_contract_v2.py:66 (all 11 tables); S4 server/app/services/magma_client.py:403,452,592 only MAGMA caller (admin.py:236-249 reuses RealMagmaClient); S5 .github/workflows/deploy-web.yml:69,76,94 (web build + Cloudflare Pages deploy), release-android.yml (APK release) |

Mistakes checked: K1 no (Postgres; photos on compose volume docker-compose.yml:38); K2 no (Alembic migrations cover all models); K3 no (status literals only in mock clients labelled "DATA CONTOH"/"Data contoh", shown on home card beranda_screen.dart:336-348, replaced by real MAGMA fetch in real mode); K4 no (CPD dup_pct=0.5); K5 N/A (OSM tiles, OSRM/ORS routing with configurable URL, no proprietary SDK).
Practices not met: S3 (all settings have defaults, config.py:10-77; MAGMA credential check only per request magma_client.py:445), S6 (no Dependabot/Renovate), S7 (no Sentry/OTel/Prometheus).

Flags: none (no proprietary components)
Strength: compose with DB + volumes, Alembic migrations, single MAGMA client module, web/APK delivery pipelines.
Weakness: no startup config validation (insecure JWT default and empty MAGMA settings accepted silently); defaults run in mock mode.
Confidence: high   Not verified: whether production actually runs MAGMA_MODE=real (default mock, labelled); CPD excludes nothing relevant (no Vue/Svelte).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes.
- Score now: **10** (M: -; P: S1,S2,S3,S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
