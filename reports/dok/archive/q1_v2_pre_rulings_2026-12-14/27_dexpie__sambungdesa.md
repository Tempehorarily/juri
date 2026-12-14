### Sarmintong (folder 27_dexpie__sambungdesa)
Type: git   Parts: Node server (+ Vercel handler) / static frontend in public/   Stack: Node.js ESM, HTML/CSS/JS, Leaflet, Three.js, Supabase REST   Commit: 0c1eaa8 2026-12-13 16:49:31 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q3,Q4,Q7 | 7 | D10: docs/MAGMA.md:32 state file `~/.sambungdesa-posko.json` vs server.mjs:679 `~/.sambungdesa-magma/sim-state.json`; docs/MAGMA.md:33 "no role authentication, no online demo" vs server.mjs:184-188 staff Bearer auth, README.md:31, docs/VERCEL.md:5-16. Q3 docs/VERCEL.md:3-14; Q4 README.md:21-23,31-33,39 + docs/VERCEL.md:16; Q7 docs/MAGMA.md:19,26,28-33 |

Flags: DOC-OUTSIDE-REPO (reference links only: MAGMA portal, Postman API doc, licence pages)
Strength: Complete component list (5/5 runtime deps with version, source, licence), attached npm audit output, accurate commands and env docs incl. Vercel production setup.
Weakness: docs/MAGMA.md has stale statements (state file path, "no auth / no online demo") that contradict the code and the other docs; no architecture diagram, no structure map, no own-API reference.
Confidence: medium (Q2 borderline: two own routes described in prose, judged not a reference)
Not verified: Supabase SQL contents vs code tables; runtime behaviour (static review only).
