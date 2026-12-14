### Cyb0x1 - Terbaik (folders 104_midasautos__selamat-api; 104_najwayogi__PANDU)
Type: git (two repos, two owners)   Parts: BE (selamat-api, NestJS) + FE (PANDU, SvelteKit SPA PWA)   Stack: NestJS 10/TypeScript, MySQL or sql.js; SvelteKit 3/Svelte 5, MapLibre   Commit: 368fc10 2026-12-13 23:51 / af93e13 2026-12-13 23:28
Aspect: Dokumentasi   Row 104 (live 103)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
| Dokumentasi | D9,D10,D11 | Q2,Q4,Q6,Q7 | 6 | see below |

- D9: no named dependency-scan result in either README or docs/ (only `npm ls`/license-checker commands, DAFTAR-DEPENDENSI.md:86-94).
- D10: selamat-api/docs/KONTRAK-API.md:53-55 lists /evacuation/events, /locations/*, /presence, /assignments, /instructions, /audit as "Belum dibuat", but src/field/field.controller.ts:16-105 defines them (the same file documents them at :57-73). Also DAFTAR-DEPENDENSI.md:47,49 SvelteKit 2.x / Vite 5.x vs PANDU/package.json:38,44 ^3.5.2 / ^8.4.2; Leaflet (DAFTAR:51, SUBMISI:86) vs MapLibre (PANDU/README.md:164); Node 18+ (DAFTAR:12) vs Node 20+ (README.md:85); PANDU/README.md:330 lists SSE /stream as a backend TODO but selamat-api/src/field/stream.ts:22 has it.
- D11: selamat-api/docs/SUBMISI-DOKUMENTASI.md:4 "Ganti bagian dalam [...]" with placeholders left at :108, :114, :130-132 ([URL repository], [URL demo], [URL video], [folder-frontend], [port]); DAFTAR-DEPENDENSI.md:92.
- No: D1-D6, D8 (D6: both READMEs' tables with name/version/source/licence cover 15/15 direct runtime deps). D7 held.
- Q2 KONTRAK-API.md:11-73; Q4 PANDU/README.md:33-57,67-89; Q6 selamat-api/README.md:56-79,137-155 + PANDU/README.md:139-160; Q7 selamat-api/README.md:170-174, PANDU/README.md:215-224. Q1 no (only a user-step flow). Q3 no, borderline: production build/start and web-server notes, but no host/platform or deploy procedure.

Flags: none (UNLISTED: "cd magma-backend-nest" folder typo in SUBMISI:99/DAFTAR:85; old name SIAGA RESPON in docs/; selamat-api/.gitignore ignores docs/ though they are tracked)
Strength: thorough READMEs for both parts (status table, env table, structure maps, conventions, limitations, complete component tables) and an API contract.
Weakness: older docs/ files (DAFTAR-DEPENDENSI, SUBMISI-DOKUMENTASI, part of KONTRAK-API) are stale: wrong versions and libraries, unfilled template placeholders, "not built" endpoints that exist.
Confidence: high   Not verified: bundle-size table (PANDU/README.md:226-260); Q3 is a borderline no.
