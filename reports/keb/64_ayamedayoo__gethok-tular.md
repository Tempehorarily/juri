### bu ika tolong acc susulan uas kami bu (folder 64_ayamedayoo__gethok-tular)
Type: git   Parts: backend (FastAPI), frontend (React/Vite), iot/mesh-gateway, iot/node-firmware   Stack: Python 3.12 FastAPI + PostgreSQL/PostGIS + Valkey; React + Vite + TS   Commit: 4de0120 2026-12-13 23:51:08 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S4,S5 | 9 (5 + 4 - 0) | S1 infra/docker-compose.yml (backend + db/postgis + valkey + ntfy + mosquitto + caddy); S2 backend/migrations/versions/0001_skema_awal.py..0007_id_pesan_mesh.py, run at backend/Dockerfile:22; S4 backend/app/magma/client.py:231,277,283,309 (single MAGMA client, base URL config.py:18); S5 .github/workflows/pages.yml:39,41,53 (build + deploy-pages) |

Mistakes checked: K1 no (PostgreSQL; photo/frame files on compose volumes), K2 no (all 28 tables in Alembic migrations), K3 no (mock levels only under "Data contoh · latihan" banner, MockBanner.tsx:33; live mode fetches MAGMA), K4 no (CPD dup_pct 0.0), K5 no (WhatsApp Cloud API optional: kanal/kirim.py:36-38, kanal/service.py:211-213).
Practices not earned: S3 (Settings all defaulted; JWT_SECRET/FERNET_KEY checked lazily at first use), S6 (no Dependabot/Renovate), S7 (no Sentry/OTel/Prometheus).

Flags: PROPRIETARY (WhatsApp Business Cloud API: optional, not counted; Microsoft Planetary Computer: hand-run script / public science data, not counted)
Notes: BORDERLINE-S4-ASSET (camera frames visual/service.py:82 and helicorder images sains/helicorder.py:520-522 fetched from *.esdm.go.id outside backend/app/magma; URLs come from MagmaClient responses; S4 kept yes). Backend live deploy on Railway per README.md:8 without in-repo config; K1 judged on the in-repo compose with volumes.
Strength: Full compose stack, versioned Alembic migrations, one MAGMA client with quota/cache, Pages deploy workflow, open-source alternatives throughout (ntfy, Valhalla, OpenFreeMap, SMS gateway).
Weakness: No startup config validation, no dependency bot, no error tracking/metrics.
Confidence: medium   Not verified: Railway volume setup for uploaded files (not in repo); whether the deployed Vercel frontend runs in mock or live mode.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, K1:no>UNVERIFIABLE, K3:no>yes.
- Score now: **9** (M: K3; P: S1,S2,S3,S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.

## Update 14 Dec 2026: Toni's answers Q-A/Q-B
- Main session: K3 no under Toni ruling Q-B.
- Score now: **10** (M: -; P: S1,S2,S3,S4,S5).
