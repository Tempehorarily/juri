### Scott Pilgrim vs. My GPA (folder 38_fadhilr2__magma_api_hack)
Type: git   Parts: backend (FastAPI, SQLite) + frontend console (React/Vite, served by backend)   Stack: Python 3.12 / TypeScript   Commit: c1e0605 2026-12-13 20:58:26 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 | S3: backend/app/config.py:27 required `app_secret` Field(min_length=32) in BaseSettings, built at startup main.py:46/119. S4: all MAGMA calls in backend/app/magma/ (client.py:79-83, token_store.py:180); scripts reuse MagmaClient. K1 no: SQLite at /data/app.db (Dockerfile:22) on a Railway volume (railway.toml:2, Dockerfile:29). K2 no: SQLModel models (models.py:17-222). K3 no: only level->term mapping (format.ts:25). K4 no: CPD dup_pct=0.2. K5 N/A: no proprietary component. |

Flags: none (no proprietary components; wa.me is a share link only, emsifa wilayah API is open data)
Strength: clean single MAGMA client package and fail-fast settings validation; all user data in a modelled SQLite DB on a persistent volume.
Weakness: no migrations (create_all + add-column helper), no compose, no CI/build pipeline, no dependency bot, no monitoring.
Confidence: high   Not verified: the Railway volume at /data is configured in the dashboard (stated in railway.toml:2 comment), not provable from the repo.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K1:no>UNVERIFIABLE.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
