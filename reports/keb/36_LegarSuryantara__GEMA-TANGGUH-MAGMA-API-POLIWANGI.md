### PijarPoliwangi (folder 36_LegarSuryantara__GEMA-TANGGUH-MAGMA-API-POLIWANGI)
Type: git   Parts: FE (React/Vite PWA, Vercel) + BE (Express 5/Knex/MySQL, Render + Aiven)   Stack: Node 22, React 18, MySQL 8   Commit: 8597ce1 2026-12-13 21:10:04 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1 | S1,S2,S3,S4 | 8 | K1: backend/api/middleware/upload.middleware.js:65-67 + report.controller.js:111-122 (report photos on local disk), render.yaml:5-41 (Render, no disk), backend/README.MD:117-119; S1: docker-compose.yml:7-46 (db+backend+web); S2: backend/database/migrations/ (12 Knex files); S3: backend/api/config/env.config.js:12-60 + backend/app.js:71-76; S4: magma.client.service.js:113 + magma.token.service.js:86-95 only |

Flags: none (no proprietary component: OSM tiles, Leaflet, web-push/VAPID)
Strength: Clean backend structure: Joi startup config check, versioned migrations, compose for the whole stack, one MAGMA client, 0.2% duplication.
Weakness: Field-report photos are written to the local disk of a Render service with no disk, so they are lost on every deploy/restart; no CI, dependency bot or monitoring.
Confidence: high   Not verified: which deploy (Render vs compose) is the live backend beyond render.yaml and README; S4 counts the token manager file as part of the MAGMA client module (two sibling files).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **8** (M: K1; P: S1,S2,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
