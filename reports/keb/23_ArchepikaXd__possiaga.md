### tempest (folder 23_ArchepikaXd__possiaga)
Type: git   Parts: fullstack (Node server + static vanilla JS/Leaflet frontend)   Stack: Node.js 22 node:http, JSON-file store, Docker/compose   Commit: 719eca8 2026-12-13 19:30:54 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S1 | 6 | S1: docker-compose.yml:2-11 starts the single server part with volume possiaga-data:/data (no DB). K1 no: db.json (src/store.mjs:7,33-37) on DATA_DIR=/data volume (Dockerfile:8, docker-compose.yml:10). K2 N/A (no database). K3 no: status comes from dated MAGMA snapshots overridden by live refresh (src/magma.mjs:26,228,244), labelled "Mode arsip ... Bukan kondisi terkini" (public/app.js:12-14). K4 no: CPD dup_pct=0.0 (public/app.js skipped by lexer). K5 no: Esri tiles only as fallback after OSM (src/server.mjs:93-94). S4 no: MAGMA also called in src/hazard.mjs:73 and cli.mjs:130. |

Flags: PROPRIETARY (Esri/ArcGIS World_Street_Map tiles, fallback only, not counted)
Strength: One-command compose setup with a persistent volume; MAGMA snapshots are dated and refreshed, never shown as current when stale.
Weakness: No startup config validation, no CI build/deploy, no dependency bot, no monitoring; MAGMA calls spread over three files.
Confidence: medium   Not verified: whether the live Railway deployment mounts a volume at /data (no Railway config in repo); public/app.js not measured by CPD (lexer error).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K1:no>UNVERIFIABLE.
- Score now: **6** (M: -; P: S1). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
