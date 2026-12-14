### Tim Mundur (folder 9_Maetrea-Hub__Geo-Sentinel)
Type: git   Parts: server (backend), web (frontend, served by server)   Stack: Node.js 26, Fastify 5, node:sqlite; React 19, Vite 8, Leaflet PWA   Commit: d8db0f8 2026-12-13 17:21:35 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | none | Q1,Q3,Q4,Q6,Q7 | 10 | Q1 README.md:106-117 (mermaid); Q3 docs/menjalankan.md:51-89; Q4 README.md:185-258; Q6 docs/menjalankan.md:107-137 + README.md:177-181; Q7 README.md:290-296 |

Mistakes checked, all no: D1 README.md:1-81; D2 README.md:153-171; D3 README.md:167 + docs/menjalankan.md:11-24 + server/.env.example; D4 README.md:126-140 + docs/api-magma.md; D5 README.md:104-147; D6 README.md:304-320 (8/8 direct runtime deps, name/version/npm/licence, 100%); D8 all commands, scripts, paths and env names exist; D9 README.md:283-288 (npm audit, 0 vulns); D10 15 claims checked (versions, Node 26, ports 8787/5173, /api/cap/feed.atom and /api/health, structure map, 68 tests, 26 rules, 7 WMS layers, 50/min-4500/day, VPS+Caddy), all match; D11 no placeholders, all relative links resolve. D7 held. Q2 no: only 2 of about 40 own routes are documented.

Flags: DOC-OUTSIDE-REPO (YouTube demo video, external terms pages, BNPB PDF; not followed)
Strength: Complete, accurate docs: install, full env table, deploy guide, MAGMA endpoint list, structure map, component table with licences, scan result, limits, all checked against source with no mismatch.
Weakness: No reference for the team's own HTTP API beyond the CAP feed and health endpoints.
Confidence: high   Not verified: outside links (not followed); server/assets/facilities-id.json mentioned at docs/menjalankan.md:103 is not committed but is the output of the documented build:facilities script with a code fallback (UNLISTED, no point).
