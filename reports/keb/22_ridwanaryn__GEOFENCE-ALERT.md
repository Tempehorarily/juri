### hore hore sebelum lulus (folder 22_ridwanaryn__GEOFENCE-ALERT)
Type: git   Parts: backend (Fastify/TS + PostGIS), web (Next.js), mobile (Flutter)   Stack: Node/TypeScript, Next.js, Flutter   Commit: 7aa8d00 2026-12-13 21:10:19 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S1,S2 | 7 | S1 docker-compose.yml:1-53 (postgres+volume, backend, web); S2 backend/src/db/migrations/001_init_postgis.sql (all 9 tables, mounted at docker-compose.yml:14) |

Checked, no mistake: K1 (Postgres default, app.ts:37-39, env.ts:24, compose volume pgdata); K2 (store.ts tables all in 001_init_postgis.sql); K3 (seed/mock/offline volcano levels are overwritten by MAGMA sync, magmaV2Client.ts:283 + scheduler.ts:26-32, or are failure fallbacks); K4 (CPD dup_pct=1.1, top dup own store.ts:809/843); K5 (Firebase optional: fcmService.ts:62,77; mobile fcm_handler.dart:110 no-op + polling map_home_screen.dart:157).
Not earned: S3 (env.ts defaults, no validation), S4 (scripts/verify-magma-once.mjs:31,40 calls MAGMA outside backend/src/ingestion/), S5 (no CI), S6 (no dependabot/renovate), S7 (no monitoring).

Flags: PROPRIETARY (Firebase FCM - 1 family, not counted: optional)
Strength: one-command compose for DB + backend + web with numbered SQL schema; DB-backed storage; Firebase fully optional.
Weakness: no startup config validation, no CI/delivery pipeline, no dependency bot or monitoring; a dev script bypasses the MAGMA client.
Confidence: medium   Not verified: S2 borderline (single numbered migration, applied only on fresh DB init); S4 borderline (only outside caller is a manual verification script); runtime behaviour not run.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **8** (M: -; P: S1,S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
