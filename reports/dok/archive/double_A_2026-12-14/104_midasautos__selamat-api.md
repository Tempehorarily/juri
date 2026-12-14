### Cyb0x1 - Terbaik (folder 104_midasautos__selamat-api; 104_najwayogi__PANDU)
Type: git (two repos)   Parts: BE (selamat-api, NestJS) + FE (PANDU, SvelteKit static PWA)   Stack: NestJS 10 / MySQL or sql.js; SvelteKit 3 / Svelte 5 / MapLibre   Commit: selamat-api 368fc10 2026-12-13 23:51 +0700; PANDU af93e13 2026-12-13 23:28 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
| Dokumentasi | D9,D10,D11 | Q2,Q4,Q6,Q7 | 6 | D9: no scan result in any doc (grep npm audit/osv/snyk/trivy/kerentanan: none). D10: selamat-api/docs/KONTRAK-API.md:53-55 says /evacuation/events, /locations/*, /presence, /assignments, /instructions, /audit are "Belum dibuat" vs src/field/field.controller.ts:16-105; DAFTAR-DEPENDENSI.md:47,49 SvelteKit 2.x / Vite 5.x vs PANDU/package.json:25,31 ^3.5.2 / ^8.4.2; PANDU/README.md:330 SSE /stream as backend TODO vs src/field/stream.ts:22. D11: docs/SUBMISI-DOKUMENTASI.md:4 "Ganti bagian dalam [...]", :108 [folder-frontend], :114 [port], :130-132 [URL repository]/[URL demo]/[URL video]. Q2 KONTRAK-API.md:13-22; Q4 PANDU/README.md:33-60; Q6 selamat-api/README.md:56-79 + 137-155; Q7 selamat-api/README.md:170-174, PANDU/README.md:215-224. |

Not mistakes: D1-D5 covered by both READMEs (README.md:5-133 BE, README.md:1-129 FE; env table BE README:100-109, FE vars all defaulted in src/env.ts + .env.example). D6: 15/15 direct runtime deps (100%) with name, version, source URL, licence (BE README:178-191, FE README:356-369). D8: all commands, scripts, files and env names exist.
Flags: none
UNLISTED: "cd magma-backend-nest" folder-name mismatch (SUBMISI-DOKUMENTASI.md:99, DAFTAR-DEPENDENSI.md:85); two docs name the app "SIAGA RESPON" while READMEs say PANDU; selamat-api .gitignore lists docs/ although docs/ is committed.
Strength: Detailed, accurate READMEs: full env table, complete component list with licence, API contract, structure maps, dev conventions and known limitations.
Weakness: Two older template-style docs (SUBMISI-DOKUMENTASI, DAFTAR-DEPENDENSI) left unfinished and out of date; no dependency scan result; no architecture diagram or deploy guide.
Confidence: medium (Q3 borderline: build/serve notes but no platform guide; SUBMISI treated as a current doc, not a plan)
Not verified: bundle-size table (PANDU/README.md:226-260) and runtime behaviour; static review only.
