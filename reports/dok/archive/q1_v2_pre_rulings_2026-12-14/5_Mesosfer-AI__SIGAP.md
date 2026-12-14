### Mesosfer (folder 5_Mesosfer-AI__SIGAP)
Type: git   Parts: backend (Rust Axum) + frontend (React/Vite PWA) + scripts (tooling)   Stack: Rust, TypeScript/Bun, Python   Commit: 401461c 2026-12-13 23:35:24 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8,D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 7 (5 + 5 - 3) | D8 docs/README.md:42-45 (Postman environment to import does not exist); D10 FEATURE-MAP.md:17 documents GET /bff/v1/hazards/simulations, absent from backend/src/routes/mod.rs:31-74 and asserted 404 in backend/tests/bff_integration.rs:921-930 (also SimulatorPanel.tsx missing FEATURE-MAP.md:42, PyShp 2.3.1 docs/README.md:75 vs requirements-tools.txt:1 3.1.14, test counts FEATURE-MAP.md:48 vs AUDIT.md:24); D11 docs/README.md:31-36,59-61 links to docs/01-PRD.md etc. (files are in docs/prd/). Q1 docs/prd/03-SYSTEM-ARCHITECTURE.md:11-53; Q2 FEATURE-MAP.md:9-30; Q3 docs/README.md:63-71; Q4 README.md:22-24,89, docs/README.md:95-97; Q6 README.md:131-136 + 111-119; Q7 README.md:28-35 |

Flags: DOC-OUTSIDE-REPO (SECURITY.md:17 Google Doc)
Strength: complete run/config/deploy docs, 100% component inventory (docs/compliance/components.csv) and dependency audit results.
Weakness: FEATURE-MAP and docs index are stale (removed simulations endpoint, missing file, wrong relative links, conflicting versions/counts).
Confidence: medium (D8 borderline: the missing Postman environment is for API testing, not for running the app; without it the score would be 8)
Not verified: nothing run; plan docs (docs/prd/*, frontend/DESIGN.md) not checked for D10/D11; external links not opened.
