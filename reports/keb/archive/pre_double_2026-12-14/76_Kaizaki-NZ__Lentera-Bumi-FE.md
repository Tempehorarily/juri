### bismillah kali ini menang (folder 76_Kaizaki-NZ__Lentera-Bumi-FE; 76_masean24__Lentera-Bumi-BE)
Type: git (two repos)   Parts: FE (Next.js 16 standalone server + /api proxy), BE (Fastify 5, PostgreSQL/node:sqlite, web-push)   Stack: TypeScript   Commit: FE 2cf8d96 2026-12-14, BE 8233796 2026-12-13
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 (5 + 2 - 0) | S3: BE src/config.ts:100-198,201,237-265 (zod + production fail-closed throw), run at src/index.ts:8, exit with message :47-52. S4: all MAGMA API calls in BE src/magma/client.ts (:286,:451,:499,:734), MagmaClient built once src/app.ts:229. K1 no: push subscriptions in Postgres (db/postgres.ts:432, compose volume pg_data). K2 no: sql/001_init.sql:9-72. K3 no: mocks gated (FE api.ts:41,76; next.config.ts:11-20; BE config.ts:239-241). K4 no: CPD dup_pct=0.5. K5 N/A: Leaflet+OSM, VAPID web-push, pg driver. |

Flags: none (no proprietary component: Leaflet/OSM tiles, PVMBG WMS, standard VAPID web-push, Postgres via pg driver - Supabase used only as plain Postgres; OSRM/Nominatim/Overpass/Photon with configurable base URLs)
Notes: BORDERLINE-S2-SINGLE (only sql/001_init.sql, run at start). BORDERLINE-S4-ASSET (BE peta.ts:189 WMS GetLegendGraphic and media.ts:174 MAGMA image proxy outside client.ts; treated as non-API). S1 no: BE compose starts postgres + backend but not the server-side Next.js frontend.
Strength: Startup config validation and a single MAGMA client class; dual-driver DB with a committed schema; no proprietary runtime dependency.
Weakness: No CI build/deploy pipeline, no dependency bot, no monitoring; compose does not start the frontend; schema is one file, not versioned migrations.
Confidence: high   Not verified: actual production DATABASE_URL on Coolify (docs say Supabase Postgres); runtime behaviour (static review only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
