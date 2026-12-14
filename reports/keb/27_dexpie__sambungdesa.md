### Sarmintong (folder 27_dexpie__sambungdesa)
Type: git   Parts: fullstack Node.js (node:http server + vanilla JS frontend; Vercel serverless api/handler.mjs + Supabase PostgREST; local mode on 127.0.0.1)   Stack: Node.js 20 ES modules, Leaflet, Three.js   Commit: 0c1eaa8 2026-12-13 16:49:31 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | none | 5 | K1 no: hosted posko data in Supabase (api/handler.mjs:46-61, server.mjs:643), local mode file on own machine (server.mjs:102-108, 679). K2 no: docs/vercel.sql:1-10, docs/vercel-magma.sql:3-15 cover both tables. K3 no: public/volcano-sim.mjs:147-155 status only from MAGMA; domain.mjs:1 fictitious labelled data. K4 no: CPD dup_pct=0.0. K5 N/A: OSM, Supabase, Vercel hosting only. S1-S7 none (no compose, only two hand-run SQL files, no startup check, MAGMA calls split over magma.mjs and magma-public.mjs, no CI, no dependency bot, no monitoring). |

Flags: none (no proprietary runtime component)
Strength: Shared state works on serverless (Supabase with revision check), schema SQL in the repo, no duplicated code, all MAGMA calls server-side.
Weakness: No delivery tooling at all: no compose, migrations, CI, dependency bot, monitoring or startup config check.
Confidence: medium   Not verified: S4 borderline (two dedicated MAGMA modules, magma.mjs and magma-public.mjs, not one file/folder; if accepted as one client, S4 yes and score 6); training-drill confirmations kept in memory only (magma-training.mjs:9) judged not K1.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
