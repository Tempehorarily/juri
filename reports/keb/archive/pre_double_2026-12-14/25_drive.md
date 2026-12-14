### SRAWUNG BUMI (folder 25_drive)
Type: drive (zip)   Parts: fullstack Next.js app (web on Vercel + admin laptop)   Stack: Next.js 16 / TypeScript / PostgreSQL-PostGIS (pg) / MapLibre   Commit: drive/zip
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | none | 5 | K1 no: user data in PostgreSQL when DATABASE_URL set (src/lib/gis-storage.ts:50-53, src/lib/events.ts:45-68), file fallback dev-only (src/lib/local-dir.ts:3-4); K2 no: all queried tables in db/postgis.sql, db/schema.sql, src/lib/storage.ts:41-77; K3 no: mock levels labelled [SIMULASI] (src/lib/magma-mock.ts:24), seed snapshot dated and stale (src/lib/snapshot-seed.ts:50); K4 no: dup_pct=0.3; K5 N/A: no proprietary component (MapLibre + OSM). S4 no: MAGMA also called from src/lib/cap-feed.ts:46, src/lib/route-zoning.ts:408, scripts/refresh_snapshot.ts:85. No compose, versioned migrations, startup env validation, CI, dependency bot or monitoring. |

Flags: none (no proprietary families)
Strength: Every user-data store has a PostgreSQL path with a full in-repo schema; no proprietary runtime services.   Weakness: No delivery tooling (compose, CI, migrations, dependency updates, monitoring) and MAGMA calls spread over three files.
Confidence: high   Not verified: whether the deployed Vercel app actually has DATABASE_URL set (without it writes go to ephemeral /tmp, recorded as UNLISTED).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **5** (M: -; P: -). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
