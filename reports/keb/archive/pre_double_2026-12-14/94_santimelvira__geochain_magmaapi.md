### Berikan Nama Tim (folder 94_santimelvira__geochain_magmaapi)
Type: git   Parts: backend (Express 5 / TS, Vercel serverless), frontend (Next.js 16 + Leaflet)   Stack: Node/TypeScript, PostgreSQL (Supabase)   Commit: c7897e7 2026-12-13 20:11:18 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none (K4 UNVERIFIABLE, rerun needed) | S3,S4 | 7 | S3 backend/src/config/env.ts:25-30 (throws on missing AUTH_SESSION_SECRET in production), run at load by backend/src/app.ts:5; S4 all MAGMA calls in backend/src/services/magmaService.ts:115,193,531 |

- K1 no: reports and dispatch orders are stored in PostgreSQL (backend/src/lib/db/postgres.ts:187, 297). The local JSON file is used only when there is no DB (reportStore.ts:441-453).
- K2 no: every table that is queried is defined in backend/supabase/schema.sql:8,19,44.
- K3 no: no volcano status literals. VOLCANO_LEVEL_MAP is a label lookup. Seed reports are labelled "[Data Skenario Uji]".
- K4 UNVERIFIABLE: CPD gives dup_pct=9.0, but the top duplications are frontend/src/types/*.ts and frontend/src/constants/attribution.ts. scripts/sync-contracts.mjs:45-60 and 65-82 copy these from backend. **Rerun needed (generated copy).** The own-code duplications left (reportStore.ts 494/660, 555/724; apiRouter.ts 346/423) come to an estimated ~1.1%.
- K5 N/A: no proprietary components. The app uses OSM tiles, Overpass, Open-Meteo, OSRM and OpenRouteService (open source, configurable base URL, OSRM fallback), plus an optional generic webhook.
- S1 no (no compose). S2 no (single schema.sql, BORDERLINE-S2-SINGLE). S5 no (no CI). S6 no. S7 no.

Flags: none (no PROPRIETARY components)
Strength: one clean MAGMA client module, and a Postgres schema that covers every table.   Weakness: no versioned migrations, compose, CI or monitoring. Only one setting is validated at startup.
Confidence: medium (K4 waits for the CPD rerun; if the rerun gives ≥2% the score becomes 6)   Not verified: K4 dup_pct after the generated copies are excluded. The frontend's deploy target (no config in the repo).

Main session update (14 Dec 2026): CPD rerun excluding the sync-contracts copies gave dup_pct=1.1, so K4 = no. Score stays 7.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session: K4 UNVERIFIABLE resolved by rerun excluding the sync-script copies; K4 = no.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
