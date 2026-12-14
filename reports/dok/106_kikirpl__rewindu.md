### semoga adam lekas pulih, feat. natha (folder 106_kikirpl__rewindu)
Type: git   Parts: server (Fastify + Socket.IO, serves built web) / web (Vite + MapLibre) / shared lib / tools   Stack: Node.js TypeScript   Commit: 8c1516d 2026-12-13 23:08 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D11 | Q1,Q2,Q4,Q6,Q7 | 9 | D11: docs/tasks/T08-server-realtime.md:4 `<diisi tim>` placeholder (13 task files linked from README.md:244), docs/SECURITY_AUDIT.md:3 unfulfilled "wajib diulang 13 Des". Q1 specs/001-replay-erupsi/plan.md:103-131 (Mermaid); Q2 plan.md:335-344 (own REST table); Q4 README.md:134-198; Q6 plan.md:150-185 + README.md:230-237; Q7 README.md:202-212 |

Checked no: D1 README.md:1-38; D2 README.md:58-68,120-124; D3 .env.example + config.ts defaults, README.md:72-75; D4 README.md:214-224 + docs/API_MAGMA.md; D5 README.md:226-228,40,216; D6 docs/KOMPONEN.md:7-25 (16/16 runtime deps, all four fields, 100%); D8 all admin subcommands/scripts/paths exist; D9 docs/SECURITY_AUDIT.md:5-15 (npm audit 0); D10 versions, Node engine, port 3000, rate limit, 60 participants, 60 s timer, stage count, hosting all match.
Flags: DOC-OUTSIDE-REPO (source/reference links only; all team docs in repo)
Strength: Thorough, accurate README with full operator walkthrough, troubleshooting, MAGMA usage, complete component list and audit result.
Weakness: Task explanation docs for judges still carry `<diisi tim>` placeholders; audit doc's "redo on 13 Dec" note left unfulfilled.
Confidence: high   Not verified: exact test count (424 claimed; 332 static call sites plus each/loop expansions); Q3 judged no (laptop-server setup is the run guide, no hosted deployment guide) but does not affect the score (P capped at 5).
