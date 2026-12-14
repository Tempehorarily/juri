### Tim Mundur (folder 9_Maetrea-Hub__Geo-Sentinel)
Type: git   Parts: server (backend) + web (frontend, built and served by server)   Stack: Node.js 26 / Fastify / node:sqlite; React 19 / Vite / Leaflet PWA   Commit: d8db0f8 2026-12-13 17:21:35 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | none | Q1,Q3,Q4,Q5,Q6,Q7 (P=6, capped 5) | 10 | D1 README.md:5-7,52-79; D2 README.md:153-171; D3 docs/menjalankan.md:11-24 + server/.env.example; D4 docs/api-magma.md:146-196; D5 README.md:104-147; D6 README.md:306-320 (8/8 runtime deps, 100%); D8 all commands/paths checked; D9 README.md:283-288 (npm audit); Q1 README.md:106-117 (Mermaid); Q3 docs/menjalankan.md:51-89; Q4 README.md:185-258; Q5 README.md:21,119,138 + docs/api-magma.md:170-192; Q6 docs/menjalankan.md:107-137 + README.md:177-181; Q7 README.md:290-296 |

Score 10 facts: no required item missing; every documented script (start, dev, test, lint, build, build:places, build:facilities, licenses), path and env var name exists in the source; component list covers all 8 direct runtime deps with version, source and licence; dependency scan result written. Q2 is no (only the CAP Atom feed and /api/health are documented out of about 50 own routes), which does not change the score.

Flags: DOC-OUTSIDE-REPO (YouTube demo video README.md:11,39; service terms pages README.md:342-348; BNPB PDF docs/metode.md:43; recorded, not opened)
Unlisted: USGS_URL (server/src/config.js:45) undocumented but defaulted; server/assets/facilities-id.json is generated, not committed.
Strength: Full set of in-repo docs (README + 4 docs files) with concrete install/deploy steps, env table, MAGMA endpoint/quota/cache notes and code map, all matching the source.
Weakness: No reference for the team's own HTTP API beyond the CAP feed.
Confidence: high   Not verified: outside links (not followed); whether the commands actually work (static check only)
