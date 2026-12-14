### kidwuzhere (folder 77_x3phir__LokaAkses)
Type: git   Parts: fullstack (Next.js + Supabase, Vercel)   Stack: Next.js 16 / TypeScript / Supabase Postgres + Storage / Leaflet   Commit: 6d1c545 2026-12-13 23:37:23 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2 | 6 | S2: supabase/migrations/202612100001_initial.sql, 202612120002_field_inspections.sql (all queried tables/RPCs). K1 no: data in Supabase DB/Storage (app/api/reports/route.ts:158,208; lib/inspections.ts:108). K4 no: CPD dup_pct=0.0. K5 no: Esri tiles (lib/map-layers.ts:70) with OSM default in switcher (lib/map-layers.ts:124-129,165). S4 no: MAGMA calls also in app/api/magma/location/route.ts:157 and app/api/magma/wms/route.ts:45. |

Flags: PROPRIETARY (Esri/ArcGIS basemap tiles, not counted: open OSM/OpenTopoMap alternative wired in the layer switcher)
Strength: Full versioned Supabase schema (tables, RLS, RPCs) lets the database be recreated; user data kept in Postgres/Storage, not on the serverless instance.
Weakness: No compose, CI build/deploy, dependency bot, startup config validation or monitoring; MAGMA HTTP calls spread over three files.
Confidence: high   Not verified: CPD skipped own file map/route-ui.inc.js (lexer error); whether field_inspections table is used anywhere (code uses a Storage JSON list instead, UNLISTED).

Main session update (14 Dec 2026): CPD rerun with the JS lexer fallback (tools/keb_cpd_jsfix.sh) read the files the ecmascript lexer had skipped. New measure: 77_x3phir__LokaAkses: files=139 measured_lines=22608 duplications=27 dup_lines=860 dup_pct=3.8. K4 = yes, so the score drops by 1.

Main session update 2 (14 Dec 2026): the K4 change above is REVERTED. The typescript lexer counts JS differently (it finds duplicates among files the standard lexer also read), so it is not the same measure. K4 = no under the standard measure; JS-LEXER is a pending ruling for Toni.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session 14 Dec 2026: typescript-lexer K4 change reverted (lexers count differently); pending ruling JS-LEXER.
- Score now: **6** (M: -; P: S2). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
