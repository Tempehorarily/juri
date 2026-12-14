### Cyb0x1 - Terbaik (folders 104_midasautos__selamat-api; 104_najwayogi__PANDU)
Type: git (two repos)   Parts: BE (NestJS API) + FE (SvelteKit static PWA)   Stack: NestJS 10/TypeORM (MySQL or sql.js), SvelteKit 3/Svelte 5 + MapLibre   Commit: selamat-api 368fc10 2026-12-13 23:51 +0700; PANDU af93e13 2026-12-13 23:28 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | none | 5 | K1 no: data in TypeORM DB (selamat-api src/database/database.module.ts:11-24); K2 no: @Entity models for all tables + synchronize (user.entity.ts:6, field.entity.ts:5-49, point.entity.ts:27 ...); K3 no: mock level labelled "Data contoh" (PANDU StatusCard.svelte:45), live status from MAGMA (status.service.ts:29-46); K4 no: CPD dup_pct 0.0; K5 N/A: MapLibre with configurable tile URL (MapView.svelte:374-377), no proprietary service. S1-S7 none: no compose, no migrations (synchronize only), config only warns (magma.service.ts:27-28, auth.module.ts:18-20), scripts/sample-krb.mjs:40 calls MAGMA outside MagmaService, no CI, no dependency bot, no monitoring. |

Flags: none (PROPRIETARY families: none)
Strength: clean structure with one MagmaService client inside the app, ORM entities for every table, mock/live switch through one data gateway (PANDU src/lib/api/client.ts:13), zero duplication.
Weakness: no deploy/ops support at all: no compose, no migrations, no startup config validation, no CI, no dependency updates, no monitoring.
Confidence: high   Not verified: deploy target (no deploy config); .svelte files outside CPD measure. Note BORDERLINE-S4-SCRIPT (only outside MAGMA call is hand-run scripts/sample-krb.mjs; S4 would become yes, score 6, if such scripts are excluded).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes, K3:no>yes.
- Score now: **5** (M: K3; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.

## Update 14 Dec 2026: Toni's answers Q-A/Q-B
- Main session: K3 no under Toni ruling Q-B.
- Score now: **6** (M: -; P: S4).
