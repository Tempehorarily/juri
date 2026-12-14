### Cikini (folder 56_al-Fajrii__Pandu)
Type: git   Parts: FE (Vite React PWA) + BE (Vercel functions, api/)   Stack: TypeScript, React, Node serverless, PostgreSQL (Neon/pg)   Commit: a80e769 2026-12-13 22:03:48 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S4 | 6 | S4: all MAGMA HTTP calls via api/magma/_auth.ts:56,105 (fetchMagmaWithBearerRetry), callers _status.ts:58, _volcanoes.ts:79, _my-location.ts:74, cron/sync-magma.ts:58 |

- K1 no: user/operator data in Postgres (api/_lib/auth.mjs:265,370; api/field-reports.ts:128); in-memory Map only when DATABASE_URL unset (auth.mjs:237,248).
- K2 no: db/schema.sql defines all 7 tables queried.
- K3 no: 'Level III SIAGA' literal (src/services/magmaService.ts:183) is initial state replaced by the live fetch (App.tsx:289-295); fallback labelled "Data simulasi".
- K4 no: CPD dup_pct 0.2.
- K5 N/A: no proprietary runtime component (OpenFreeMap tiles, OSM routing, optional OpenRouteService; Google Maps only as an outbound link, maps-link.ts:48).
- S1/S2/S3/S5/S6/S7 no: no compose, single schema.sql (BORDERLINE-S2-SINGLE), no startup check, no CI, no dependency bot, no monitoring.

Flags: none (no proprietary families)
Strength: single MAGMA client module with token retry; complete SQL schema for every table; fully open map/routing stack.
Weakness: no versioned migrations, no CI/build pipeline, no config validation at startup, no monitoring.
Confidence: high   Not verified: runtime behaviour (static review); whether DATABASE_URL is set in the deployment.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Score now: **5** (M: K3; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
