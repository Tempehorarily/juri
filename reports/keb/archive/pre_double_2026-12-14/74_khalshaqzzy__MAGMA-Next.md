### Fuad Tampoboussono (folder 74_khalshaqzzy__MAGMA-Next)
Type: git   Parts: BE (apps/api NestJS api + worker), FE (apps/web React/Vite SPA served by Caddy), packages/shared   Stack: TypeScript, PostgreSQL/PostGIS, Docker Compose on a VM   Commit: 7736eca 2026-12-13 16:40:15 +0000
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S3,S4,S5 | 10 | S1 deploy/compose/docker-compose.remote.yml:10,49,128,177 (postgres, api, worker, edge); S2 apps/api/src/database/migrations/0001..0017 + migrator.ts:10; S3 apps/api/src/config/env.ts:24,275-281 run at main.ts:6 / worker.ts:24; S4 apps/api/src/modules/magma/ (magma-http.client.ts:106, magma-auth.service.ts:160); S5 .github/workflows/deploy.yml:125 |

Mistakes checked:
- K1 no: user/operator data in Postgres (contacts.service.ts:138; migrations) with compose volume pgdata; in-memory items are a simulator SMS preview outbox and an expiring AI cache.
- K2 no: Kysely queries covered by 17 numbered SQL migrations (0001_core_schema.sql:177 CREATE TABLE bpbd_contacts).
- K3 no: volcano levels in apps/web/src/mocks/fixtures/magma-snapshot.json are a dated capture used only in mock/test mode (lib/data/queries.ts:26, mode.ts:1-2); default is the live provider.
- K4 no: CPD dup_pct=0.7 (top copy status-firewall.ts / web firewall.ts is hand-kept, but total below 2%).
- K5 no: 6 proprietary families, all optional in code; 5 of 6 also have an open-source alternative named in apps/api/src/modules/compliance/software-inventory.ts:322-424.
- S6 no (no Dependabot/Renovate), S7 no (no metrics/tracing/error tracking).

Flags: PROPRIETARY (Vertex AI/Gemini incl. Live API, Google Maps Platform [Places, Routes, Route Optimization, Weather, Air Quality, Elevation], Google Earth Engine, Telegram Bot API, Resend, Google Sign-In; 0 counted). Note BORDERLINE-S4-SCRIPT: hand-run fixture scripts (scripts/capture-fixtures.mjs, apps/web/scripts/capture-location-fixtures.mjs, capture-wms-fixtures.mjs) call MAGMA directly.
Strength: Full compose stack (db, migrate, api, worker, edge) with versioned migrations, zod startup config check, single MAGMA client and an SSH deploy workflow.   Weakness: No dependency-update bot and no monitoring beyond logs/health.
Confidence: high   Not verified: whether deploy.yml actually ran (no history); S4 depends on the open BORDERLINE-S4-SCRIPT ruling.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **10** (M: -; P: S1,S2,S3,S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
