### USU Sang Puncak (folder 10_secretone12__puncak-siaga)
Type: git   Parts: backend (Express 5 + SQLite, Docker), frontend (React 19 + Vite 8, Vercel)   Stack: Node.js   Commit: 0e24a79 2026-12-13 17:14:42 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q1,Q2,Q3,Q4 | 7 | D10: README.md:85/:97 say backend default port 3001, but backend/src/config/env.js:11 default 3000 and backend/.env.example:1 PORT=3000; README.md:110 `docker run -p 3001:3001` vs backend/Dockerfile ENV PORT=7860; README.md:56 hosting Railway vs backend/API_CONTRACT.md:4 Render. D11: backend/API_CONTRACT.md:4 "(isi setelah backend di-deploy ke Render)". Q1 README.md:34-41 ASCII architecture diagram; Q2 backend/API_CONTRACT.md:29-449 (8 own endpoints with params and example responses); Q3 production backend/Dockerfile + README.md:105-111 docker build/run; Q4 frontend/README.md:20-26 five-step demo flow |

No mistake for D1-D6, D8, D9: description README.md:1-30; install/run for both parts README.md:58-111; env template + required MAGMA_APP_ID/SECRET named; MAGMA use README.md:43-49; component list README.md:113-156 covers 21/21 runtime deps with all four fields; all documented commands/files exist; npm audit result README.md:166-171 + docs/npm-audit.png.png. D7 HELD, Q5 DROPPED.

Flags: DOC-OUTSIDE-REPO (live demo/repo links README.md:5-6, Natural Earth link frontend/README.md:32; not followed)
Strength: complete SBOM table (100% coverage), full API contract with examples, ASCII architecture diagram, npm audit evidence.
Weakness: port numbers in README contradict the code/template/Dockerfile, hosting platform inconsistent (Railway vs Render vs Hugging Face frontmatter), placeholder left in API_CONTRACT.md.
Confidence: high   Not verified: "69 active volcanoes" count (data-driven from MAGMA, not checkable statically); outside links not opened.
