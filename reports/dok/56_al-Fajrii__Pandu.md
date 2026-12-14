### Cikini (folder 56_al-Fajrii__Pandu)
Type: git   Parts: FE (Vite React PWA, src/) + BE (Vercel serverless, api/)   Stack: React 18/TS/Vite 6, MapLibre, Dexie, Neon PostgreSQL, Vercel   Commit: a80e769 2026-12-13 22:03:48 +0700
Aspect: Dokumentasi
Docs read: README.md (106 lines, UTF-16), docs/TDD-pandu.md (505 lines, design spec: plan, not checked for D10/D11). docs/AGENTS-pandu.md excluded (AI-assistant file).

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D2,D6,D9 | Q1,Q2,Q3,Q6 | 6 | D2: README.md:84-87 only `npm run dev` (= `vite`, package.json); vite.config.ts serves no api/; no local or deploy command for the api/ serverless part (README.md:102-106 notes only). D6: README.md:38-43 tech list only, 0/8 runtime deps with version+source+licence. D9: no scan result in any doc. Q1: TDD:36-46 ASCII architecture diagram. Q2: TDD:295-335 own API table + example response. Q3: README.md:98-106 Vercel, vercel.json, production env vars, build command. Q6: README.md:45-62 structure map + README.md:89-100 typecheck/test notes |

Flags: none
Strength: Clear README with features by role, an env var list pointing to .env.example, DB init, a structure map and Vercel deploy notes. Every README claim checked (endpoints, structure, function count, roles, polling) matches the source.
Weakness: No way to run the serverless backend locally, no component list with licences, no dependency scan result. UNLISTED: the README is UTF-16 encoded; the TDD architecture names Leaflet/Prisma/TanStack (planned), which differs from the real stack; .env.example lacks SAR_INVITE_CODE, ADMIN_INVITE_CODE and CRON_SECRET.
Confidence: medium   Not verified: D2 is borderline (it depends on whether Vercel deploy notes count as the run step for the api/ part). Treating TDD-pandu.md as a plan (it calls itself the "source of truth" but has a 48-hour plan and open decisions) affects D10 and is a judgement call. If both went the other way: D2 no gives 7; TDD checked for D10 gives a D10 yes (Leaflet/Prisma vs package.json), back to 6.
