### polines ijin tampil (folder 58_gazfath12__tim-polines-ijin-tampil)
Type: git   Parts: API (Express, Vercel/Docker), worker (Cloudflare Workers cron), web PWA (Next.js), Android widget (prototype)   Stack: TypeScript/Node, Supabase Postgres/PostGIS, Kotlin   Commit: 45a3560 2026-12-13 22:47:39 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K3,K5 | S2,S3 | 5 | K3: apps/android-widget/app/src/main/java/id/phandu/widget/PhanduWidgetProvider.kt:35 fixed "Gunung Merapi: SIAGA" credited to MAGMA, no fetch; apps/web/src/components/SatelliteMapClient.tsx:135,155 Merapi Awas/Waspada literals shown when no token or zero events (SatelliteMapClient.tsx:90,126; map/page.tsx:75). K5: Esri tiles only basemap, SatelliteMapClient.tsx:59,67, no open alternative; Cloudflare KV magmaClient.ts:115. S2: supabase/migrations/0001..0006 (0001_init.sql:12). S3: apps/api/src/config/env.ts:27-38 zod schema throws at startup, imported by apps/api/src/index.ts:2. |

Not mistakes: K1 no (user data in Supabase: auth.repository.ts:14, locations.repository.ts:31); K2 no (all tables/RPCs in migrations); K4 no (CPD dup_pct=0.0).
Not practices: S1 no (compose has only `api`, worker not started); S4 no (scripts/magma-login.sh:13, scripts/check-magma-endpoints.mjs:487, scripts/inject-volcanoes.sh:35 call MAGMA outside apps/worker/src/magmaClient.ts); S5 no (no workflows); S6 no; S7 no (pino logs only).

Flags: PROPRIETARY (Esri/ArcGIS tiles: counted; Cloudflare KV: counted, BORDERLINE-K5-CACHE). Notes: BORDERLINE-S4-SCRIPT, BORDERLINE-S1-ONE. UNLISTED: web push subscribe posts to /api/v1/notifications/subscribe, which the API does not define.
Strength: clean repository layer over Supabase with six numbered migrations and a fail-fast zod env check.   Weakness: Esri-only basemap with no open alternative, and hard-coded Merapi status in the Android widget and the map fallback.
Confidence: medium   Not verified: whether the Android widget counts as a main path (README calls it a prototype); web deploy target unknown; S4 depends on the open script ruling.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **6** (M: K3,K5; P: S2,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
