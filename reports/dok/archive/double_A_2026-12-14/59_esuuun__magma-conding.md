### Conding (folder 59_esuuun__magma-conding)
Type: git   Parts: apps/server (Express API + worker), apps/web (React/Vite), packages/core, api/index.mjs (Vercel wrapper)   Stack: Node.js 24, TypeScript, SQLite   Commit: 5e97558 2026-12-13 22:52:41 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | none | Q1,Q2,Q3,Q4,Q6,Q7 (P=6, capped 5) | 10 | Q1 TSD_GARIS_v2.0.pdf p.10 App. B sequence diagram; Q2 TSD p.6-7 §7 endpoint table + /api/cek-izin example; Q3 README.md:76-86; Q4 README.md:46-60; Q6 TSD p.2 Fig.1 + README.md:11,71; Q7 README.md:86, docs/SECURITY_AUDIT.md:18-21 |

D1-D11 all no: README.md:1-28 (name, problem, features), :62-72 (install/run), .env.example + README.md:67 (config), :30-40 (MAGMA usage), :32 + TSD p.2 (architecture), docs/LICENSES_AND_COMPONENTS.md:7-28 (19/20 direct runtime deps with name, version, npm URL, licence = 95%), docs/dependency-audit.txt (npm audit 0 vulnerabilities). Every command, script, env var and page route checked exists; port 3001, Node 24, versions, Vercel hosting, login cooldown and archive fallback claims match source. No placeholders or broken relative links.

Flags: DOC-OUTSIDE-REPO (app URL README.md:9,44; Postman link in proposal)
Strength: compact, accurate README with a working scenario, deploy guide and a complete, sourced component list.   Weakness: architecture, API reference and structure overview live mainly in plan PDFs (TSD/PRD) that differ from the delivered stack (pnpm/Drizzle vs npm/node:sqlite).
Confidence: medium (Q6 borderline; even without it P stays at the cap of 5, score unchanged)   Not verified: git-history note in SECURITY_AUDIT.md (shallow clone); plan documents not checked for D10/D11 by rule.
