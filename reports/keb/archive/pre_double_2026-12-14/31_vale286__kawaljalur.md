### One and Only (folder 31_vale286__kawaljalur)
Type: git   Parts: fullstack Next.js (API routes + UI)   Stack: Next.js 16 / React 19 / TypeScript, node:sqlite, Leaflet   Commit: 49b460a 2026-12-13 20:49:26 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1 | 6 | S1: docker-compose.yml:2-29 (app, SQLite on volume :18) + caddy :31-44. K1 no: SQLite on compose volume (db.ts:42-64, docker-compose.yml:15,18). K2 no: db.ts:35-71 CREATE TABLE. K3 no: snapshot only as labelled stale fallback (magma-client.ts:185-202, HeaderBar.tsx:117-121). K4 no: dup_pct 0.0. K5 N/A: OSM tiles (MapCanvas.tsx:302), no proprietary runtime component. S4 no: scripts/warm-cache.mjs:98, fetch-samples.js:102, scripts/sample-corridors.mjs:275 call MAGMA outside magma-client.ts. |

Flags: none (no proprietary families)
Strength: Clean single-module MAGMA client for the app, persistent SQLite via compose volume, schema in code, zero duplication.
Weakness: No migrations, no startup config validation, no CI build/deploy, no dependency bot, no monitoring; maintenance scripts call MAGMA directly.
Confidence: high   Not verified: whether the live deployment uses the compose/VPS path or Vercel mode (localStorage); no history checks.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **7** (M: -; P: S1,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
