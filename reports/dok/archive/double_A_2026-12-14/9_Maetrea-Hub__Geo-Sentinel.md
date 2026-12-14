### Tim Mundur (folder 9_Maetrea-Hub__Geo-Sentinel)
Type: git   Parts: server (BE) + web (FE, served by server)   Stack: Node.js 26, Fastify, node:sqlite; React 19, Vite, Leaflet   Commit: d8db0f8 2026-12-13 17:21:35 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | none | Q1,Q3,Q4,Q6,Q7 | 10 | Q1 README.md:106-117 (Mermaid); Q3 docs/menjalankan.md:51-89; Q4 README.md:197-258; Q6 docs/menjalankan.md:107-137 + README.md:177-181; Q7 README.md:290-296 + docs/menjalankan.md:39-41 |

No mistakes: D1 README.md:1-79; D2 README.md:153-171; D3 docs/menjalankan.md:11-24 + server/.env.example; D4 docs/api-magma.md:9-37; D5 README.md:104-147; D6 README.md:306-320 (8/8 direct runtime deps, 100%); D8 all commands/scripts/paths exist; D9 README.md:283-288 (npm audit); D10 versions = lockfile, port 8787 = config.js:23, 68 tests, 26 rules, 7 WMS layers, structure map all match; D11 no placeholders, all relative links resolve. Q2 no (only 2 of ~45 own routes documented).

Flags: DOC-OUTSIDE-REPO (YouTube video README.md:11, external terms/PDF links; not opened)
Strength: Complete, accurate docs set: install, env table, deploy guide, MAGMA usage, method, limits, full component list with licences.
Weakness: No reference for the team's own HTTP API (only the CAP Atom feed and /api/health are described).
Confidence: high   Not verified: SQLite/Caddy versions (not pinned in repo); facilities-id.json is a generated file not committed (noted, not counted).
