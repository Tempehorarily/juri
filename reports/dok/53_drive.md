### tahu bulat dadakan (folder 53_drive)
Type: drive/zip (extracted)   Parts: backend (Fastify/Node 22/PostgreSQL), apps/web (React/Vite PWA)   Stack: TypeScript, Fastify 5, React 19, Leaflet, Supabase, Vercel   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D2,D6,D9,D10 | Q1,Q2,Q3,Q4,Q6,Q7 | 6 (5 + 5 - 4) | see below |

Mistakes:
- D2: the frontend `apps/web` has no install command. `apps/web/BACKEND_INTEGRATION.md:9-20` gives only `cp .env.example .env` and `npm run build`. `GeoLearn-Admin.md:20` and `backend/README.md:68-69` give `npm run dev/build/preview` but no `npm ci/install`. The only `npm.cmd ci` lines run from `backend/`. The backend part is complete (`backend/README.md:5-11`).
- D6: there is no component list. Only `backend/README.md:74` names web-push (MPL-2.0), with no version. That covers 0 of 8 direct runtime deps (0%).
- D9: the docs give no dependency scan result. `docs/CI-CD.md:5-9` is a "Syarat lulus" (pass condition) table, not a result. `docs/Delivery.md:39` says the dependency audit is still pending.
- D10: `backend/README.md:14` says "GeoMap mengembalikan manifest kosong dan 404 untuk tile sampai pilot siap". This contradicts `backend/src/server.ts:36-37` + `bundled-map-cache.ts:2-9`, which always load the bundled `geomap-snapshot.json` with the KRB gempa layer. It also contradicts `backend/README.md:61` in the same file ("Snapshot WMS resmi dibundel..."). Supporting: root `README.md:6` says the stage only produces specs and run instructions come after implementation.

Practices:
- Q1: Mermaid diagrams in `docs/architecture/Sistem.md:21-39` (flowchart) and `:67-83` (sequence).
- Q2: `docs/architecture/API-Frontend.md:32-72`, `:119-125` (routes with bodies and example responses) and `GeoLearn-Admin.md:37-44`.
- Q3: Vercel deploy in `Environment.md:17-19` and `:29-33` (root directory, Fastify preset, production env vars), `GeoLearn-Admin.md:20` (rewrites), `backend/README.md:16` (compose).
- Q4: `Delivery.md:21-24` (demo flow), `GeoLearn-Admin.md:3`, `Akun-Warga.md:3-5`, `backend/README.md:68-70`.
- Q6: structure map in `project-audit-pm.md:23-36`, plus test command `backend/README.md:9` and `CI-CD.md:13`.
- Q7: `project-final-handover.md:68-73` (open issues), `backend/README.md:30` (login error states and what to do).

Flags: DOC-OUTSIDE-REPO (Supabase docs, GitHub web-push, a Drive folder link in `docs/design/animation-assets-inventory.md:4`). UNLISTED: the documented `docker compose up --build backend` would fail, because `Dockerfile:5-7` does not copy `tsconfig.build.json`. Root README is stale. `docs/product/*` are older duplicates with broken links. AI-assistant files (`AGENTS.md`, `GeoSAGA_Master_Project_Instruction.md`, `docs/skills`, `.agents`) are not counted.
Strength: a large and largely accurate backend guide (scripts, env template, ports, admin and OAuth setup, API contract with examples, Vercel notes).   Weakness: no frontend install steps, no component/licence list, no recorded dependency scan, and a stale root README and GeoMap status line.
Confidence: medium   Not verified: whether the CI-CD.md npm audit line was meant as a result (read as a pass condition). Many plan or phase-record docs (Rancangan/Usulan/reports) were not checked for D10/D11 by rule.
