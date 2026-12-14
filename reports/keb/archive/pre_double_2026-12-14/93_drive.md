### Engineer from Merjosari (folder 93_drive)
Type: drive/zip   Parts: fullstack (Next.js app + API routes)   Stack: Next.js 16 / TypeScript, Supabase (Postgres + Storage), MapLibre   Commit: drive/zip
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K5 | S2,S4 | 6 | K5: CARTO basemap default and only basemap `src/components/ui/map.tsx:50-51`, used by `src/components/shared/jagra-map.tsx:292` with no styles override, no open alternative wired or stated (README.md:92 only lists "OpenStreetMap / CARTO"); RainViewer radar `jagra-map.tsx:215` on by default (`overview-view.tsx:34`), no alternative. S2: `supabase/migrations/20261213_jagra_core_schema_and_rls.sql:4-153` (all tables used; single file, BORDERLINE-S2-SINGLE). S4: all MAGMA calls in `src/server/repositories/magma.repository.ts:157,277`; no other own file calls the MAGMA host. |

No: K1 (all user data in Supabase: `reports.service.ts:213`, `upload/route.ts:85`, `relay.service.ts:108`), K2 (migration covers every table used), K3 (level literals are only label maps for fetched MAGMA levels), K4 (CPD dup_pct 0.0, no duplications), S1 (no compose), S3 (env checks are lazy, inside request paths, `src/lib/env.ts:111`), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no Sentry/OTel/metrics).

Flags: PROPRIETARY (CARTO basemaps: counted; RainViewer: counted; Google Gemini: not counted, optional at `gemini.repository.ts:63` and alternative stated at README.md:94 (Ollama + Llama/Qwen); Esri/ArcGIS tiles: not counted, fallback behind OSM primary at `poster/map-tile/route.ts:29-30`)
Strength: clean MAGMA repository layer with a DB-backed token cache, full Supabase migration and no duplicated code.   Weakness: interactive maps depend on CARTO's hosted basemap with no open basemap option; no compose, CI, startup config check or monitoring.
Confidence: medium (S2 rests on the single-migration open question; if ruled no, score 5)   Not verified: history (zip); deploy target (no deploy config in the source).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K5:yes>no.
- Score now: **7** (M: -; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
