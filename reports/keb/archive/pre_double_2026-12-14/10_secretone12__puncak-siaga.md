### USU Sang Puncak (folder 10_secretone12__puncak-siaga)
Type: git   Parts: backend (Express + SQLite, Docker), frontend (React/Vite, Vercel)   Stack: Node.js, React, Leaflet   Commit: 0e24a79 2026-12-13 17:14:42 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3 | 6 | S3: backend/src/config/env.js:16-17,22-26 (zod, process.exit(1)), loaded at backend/src/app.js:6. K1 no: user data in browser localStorage (frontend/src/api.js:73-83); server SQLite holds caches/tokens only. K2 no: backend/src/db/client.js:14-104. K3 no. K4 no: CPD dup_pct=0.0. K5 N/A: OSM/Overpass only. |

Flags: none (no proprietary runtime component; Gemini/ChatGPT named only as AI tools in README.md:184-185)
Strength: Clean config validation at startup and a MAGMA client folder (services/magma) used by the app; no duplication, schema in code.
Weakness: No compose, migrations, CI, dependency bot or monitoring; a manual probe script (backend/scripts/probe-magma.js) calls MAGMA outside the client module, which costs S4 under a strict reading.
Confidence: medium   Not verified: backend deploy target (Railway inferred from frontend/src/api.js:3, no config in repo); S4 borderline (hand-run script; if excluded, S4 yes and score 7).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
