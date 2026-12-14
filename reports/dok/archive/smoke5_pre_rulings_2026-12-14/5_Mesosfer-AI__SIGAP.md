### Mesosfer (folder 5_Mesosfer-AI__SIGAP)
Type: git   Parts: backend (Rust Axum), frontend (React/TS Vite PWA), scripts (tooling)   Stack: Rust, TypeScript, Python   Commit: 401461c 2026-12-13 23:35:24 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8 | Q1,Q2,Q3,Q4,Q5,Q6,Q7 | 9 (5 + 5 - 1) | D8: docs/README.md:44-45 tells reader to import `../magma-openapi-v2.postman_collection.json` and `../magma-openapi-v2.postman_environment.json`; collection is only at docs/collection/, environment file absent from source. Q1 docs/prd/03-SYSTEM-ARCHITECTURE.md:11-53; Q2 FEATURE-MAP.md:7-30; Q3 docs/README.md:63-71; Q4 README.md:22-24, docs/README.md:95-97; Q5 README.md:18, docs/README.md:53; Q6 README.md:133-136 + README.md:111-119; Q7 README.md:28-35, :75-77 |

No-mistake evidence: D1 README.md:5-35; D2 README.md:39-63, 93-107; D3 backend/.env.example + README.md:49-55; D4 docs/README.md:53, docs/prd/02; D5 README.md:68, 133-134; D6 docs/compliance/components.csv 34/34 direct deps with name/version/source/licence (100%); D9 docs/compliance/AUDIT.md:9-11 (bun audit, OSV). D7 HELD.

Flags: DOC-OUTSIDE-REPO (SECURITY.md:17 Google Docs link; other web links)
UNLISTED: docs/README.md:31-36 broken relative links to docs/prd/*; docs/README.md:75 PyShp 2.3.1 vs requirements pyshp==3.1.14.
Strength: Very complete docs: run/deploy guides, env table, full component inventory with licences, audit results, API feature map with Swagger.
Weakness: docs/README.md points to Postman files at wrong paths, one of which does not exist.
Confidence: high   Not verified: whether docs/prd planning content matches the final code in detail (not an instruction set); nothing was run.
