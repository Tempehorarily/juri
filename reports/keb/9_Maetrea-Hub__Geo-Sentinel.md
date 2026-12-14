### Tim Mundur (folder 9_Maetrea-Hub__Geo-Sentinel)
Type: git   Parts: BE (server, Node/Fastify + SQLite), FE (web, React/Vite, served by server)   Stack: Node.js, React, Leaflet   Commit: d8db0f8 2026-12-13 17:21:35 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 | S3: server/src/config.js:3-5, 21-22 (req() throws on missing MAGMA_APP_ID/SECRET_KEY, loaded via server/src/index.js:8); S4: server/src/magma.js:98-176 sole MAGMA client (login 110, rawFetch/fetchOnceMore), media.js:64 goes through magma.js, wms.js WMS ignored |

Mistakes checked: K1 no (user data in SQLite file server/src/db.js:7, target unknown; in-memory Maps are caches/rate limits). K2 no (CREATE TABLE in server/src/db.js:9-125). K3 no (status from MAGMA; level literals are UI tiers). K4 no (CPD dup_pct 0.0). K5 N/A (no proprietary component: OSM + EOX open tiles, standard Web Push, ntfy, open data APIs).
Practices not earned: S1 (no compose), S2 (inline try/ALTER in db.js, not versioned migrations), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no metrics/error tracking).

Flags: none (no proprietary families)
Strength: single well-guarded MAGMA client and fail-fast config at startup; all-open-source runtime stack.
Weakness: no compose, migrations, CI pipeline, dependency bot or monitoring.
Confidence: high   Not verified: duplication in server/src/alerts.js and server/scripts/third-party-licenses.js (skipped by the CPD lexer); actual deploy target (no deploy config in repo, docs describe a VPS).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
