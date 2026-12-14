### 你承諾的免費資料在哪裡 (folder 7_arkha10__NETRA-SIAGA)
Type: git   Parts: BE (services/api, FastAPI) + mobile (apps/mobile, Flutter) + shared Dart contracts   Stack: Python/FastAPI/SQLAlchemy/Alembic, Flutter   Commit: 23bb0bc 2026-12-13 15:54:08 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K2 | S1,S3,S4 | 7 | K2: queries at services/api/app/api/v1/sos.py:127,135 use app.models.*, which is not in the repo (.gitignore:35 `models/`); only migration alembic/versions/0001_initial_netra_siaga.py:24-27 calls Base.metadata.create_all on those missing models, so there is no schema. S1: infra/docker-compose.yml:2,19,31,50 (postgres, valkey, api, caddy). S3: core/config.py:76-79 run at main.py:32/126. S4: all MAGMA calls in services/magma/ (token_provider.py:110, client.py:306). |

K1 no (Postgres with compose volume; in-memory only cache/sockets). K3 no (no status literals; seed data labelled [SIMULASI]). K4 no (CPD dup_pct=1.3). K5 N/A (no proprietary component: self-hosted llama.cpp and ntfy, both optional; no Firebase/Maps). S2 no (the single Alembic revision holds no table definitions). S5 no (no CI). S6 no. S7 no (only JSON MAGMA counters at api/v1/magma.py:132).

Flags: PARTIAL-SOURCE (services/api/app/models/ missing, likely swallowed by .gitignore:35 `models/`). PROPRIETARY: none.
Strength: Clean MAGMA adapter folder and a full compose stack (Postgres/PostGIS, Valkey, API, Caddy, optional self-hosted AI and push).   Weakness: The ORM model package is not committed, so the database schema cannot be recreated from the source.
Confidence: medium   Not verified: whether app/models was left out on purpose; S3 is narrow (only JWT_SECRET in production); S7 borderline (in-process counter route treated as not monitoring).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session: K2 set to no by ruling R12.
- Score now: **8** (M: -; P: S1,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
