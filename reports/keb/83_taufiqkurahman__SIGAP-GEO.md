### Josjis Horizon University (folder 83_taufiqkurahman__SIGAP-GEO)
Type: git   Parts: BE (server.js, Express) + static FE (public/index.html, served by server.js)   Stack: Node.js/Express 5, Upstash Redis REST, Leaflet   Commit: 0b2951f 2026-12-13 21:57:51 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K5 | S4 | 5 | K5: @upstash/redis required (package.json:10; server.js:10-13, 85, 340, 413, 476-507), not optional, no OSS alternative wired or stated. S4: all MAGMA API calls in server.js:124-133, 164-171, 199-206, 235-242; frontend calls only /api/* (public/index.html:958, 1283, 1318-1327). |

No: K1 (reports/leaderboard in external Redis; photos in /tmp/uploads but deploy target unknown), K2 (key-value store, schemaless), K3 (volcano level derived from fetched ga_status, index.html:987-998), K4 (CPD dup_pct 0.0, 1 file measured). S1/S2/S3/S5/S6/S7 absent (no compose, migrations, startup check, CI, dependency bot, monitoring).

Flags: PROPRIETARY (Upstash Redis REST SDK: counted)
Strength: One server file holds every MAGMA call; the frontend only uses the app's own /api routes.
Weakness: All stored data depends on Upstash's REST SDK, with no open-source alternative; no CI, compose or startup config check.
Confidence: high   Not verified: deploy target (no deploy config in repo); the frontend's inline JS is outside the CPD measure (root index.html is an identical hand-kept copy of public/index.html, UNLISTED).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **5** (M: K5; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
