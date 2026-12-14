### HIMAFI WAHANA EXPRESS (folder 99_drive)
Type: drive/zip   Parts: FE (static HTML/CSS/JS, root) + BE (backend/)   Stack: vanilla JS + Leaflet; Node >=20 / Express / PostgreSQL (Neon) / Vercel   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9,D10 | Q1,Q2,Q3,Q6 | 6 | D6: no component list, 0/11 backend runtime deps (only api.md:137 names web-push + licence). D9: no scan result in any doc. D10: README.md:92 says volcano/quake/landslide/tsunami still sample data until vsi-endpoints.js paths are filled, vs backend/src/config/vsi-endpoints.js:17-43 (filled) and BACKEND.md:23 / backend/docs/api.md:87-92 (real data); backend/README.md:98 "all TODO except press-release" vs vsi-endpoints.js; README.md:189 "52 halaman" vs 56 routes (src/js/routes.js:11-80). Q1 backend/README.md:5-15; Q2 backend/docs/api.md:12-185; Q3 backend/README.md:69-94; Q6 README.md:106-128, backend/README.md:107-153 |

Flags: UNLISTED (README.md:54-61 demo login in docs, dummy mock-mode accounts)
Strength: Full own-API reference, deploy guide for Vercel+Neon, architecture diagram, structure maps with how-to-extend notes; every documented command and path exists.
Weakness: Stale status statements contradict the code and other docs; no component list; no dependency scan result.
Confidence: medium (Q4 and Q7 borderline no; either as yes gives 7)   Not verified: nothing run (static only); Figma file named but not in source.
