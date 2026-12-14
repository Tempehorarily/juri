### bu ika tolong acc susulan uas kami bu (folder 64_ayamedayoo__gethok-tular)
Type: git   Parts: BE (FastAPI), FE (React/Vite), IoT mesh gateway + node firmware   Stack: Python/Postgres-PostGIS/Valkey, TypeScript/MapLibre   Commit: 4de0120 2026-12-13 23:51:08 +0700
Aspect: Keberlanjutan (independent double scoring)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S3,S4,S5 | 10 | S1 infra/docker-compose.yml:7-48 (db+valkey+backend, DATABASE_URL to db at :31); S2 backend/migrations/versions/0001-0007 (Alembic, run at Dockerfile:24); S3 backend/app/core/config.py:19,29,68,70,87 typed settings with Literal/bounds, built at startup main.py:60/125; S4 backend/app/magma/client.py:231,277,283,309 only MAGMA HTTP, others call MagmaClient.get(); S5 .github/workflows/pages.yml:38-58 build + deploy-pages. K1 no (Postgres records); K2 no (models + migrations); K3 no (fixture/mock only, mock labelled MockBanner.tsx:33); K4 dup_pct 0.0; K5 no (WhatsApp optional, kanal/kirim.py:35-37) |

Score: P = 5, M = 0 -> 5 + 5 - 0 = 10.

Flags: PROPRIETARY (WhatsApp Cloud API / Meta: optional, not counted)
Strength: Clean architecture for long-term use: compose with DB, Alembic migrations, typed validated settings, one guarded MAGMA client, no duplication.
Weakness: No dependency bot and no metrics/tracing/error tracking; the only deploy workflow publishes the mock-mode demo, the live Vercel/Railway deploys have no file in the repo.
Confidence: high   Not verified: whether the live Railway backend runs MAGMA_MODE=live (default is fixture, config.py:19) and whether it has a persistent volume for damage photos (no Railway config in repo).
