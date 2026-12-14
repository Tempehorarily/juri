### Satu Tambah Satu Sama Dengan Tiga (folder 60_Elnathz__JagaMobileApp)
Type: git   Parts: backend (Rust axum + PostgreSQL), mobile (Flutter), static download page (nginx)   Stack: Rust/axum/sqlx, Flutter/drift, Docker Compose + Caddy   Commit: 415f021 2026-12-14 00:16:35 +0700
Aspect: Dokumentasi (row 60, live row 59)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q2,Q3,Q4 | 8 | D10: README.md:72 (and :78) claims Gempa Bumi / Potensi Tsunami / Gerakan Tanah views; none in apps/mobile/lib (grep), no backend route (services/backend/src/lib.rs:209-224), mobile only uses WMS layer KRB_GA (volcano_map_screen.dart:1178), and docs/CONTENT_SOURCES.md:13 says those MAGMA endpoints have no backend reference. Q1 docs/FLOWCHART.md:271-288 (Mermaid architecture); Q2 contracts/openapi.yaml (75 paths, all present in lib.rs), linked README.md:170; Q3 docs/RELEASE_AND_ROLLBACK.md:5-10,38-43,82-85; Q4 docs/FLOWCHART.md:93-198 + docs/DEMO_RUNBOOK.md:3-8 |

No mistake: D1 README.md:1-60; D2 README.md:99-137 (backend + mobile commands), web served via infra/proxy/docker-compose.web.yml (HTTPS_PROXY_RUNBOOK.md:11); D3 .env.example + README.md:112,125,134; D4 README.md:92 + docs/MAGMA_MAPPING.md:18-28; D5 README.md:86-93; D6 docs/LICENSES.md:5-13 complete for 21 of 41 direct runtime deps (51%, borderline; backend row has no version value); D8 all commands/scripts/env names exist; D9 docs/RELEASE_AND_ROLLBACK.md:12 (cargo audit findings named as exceptions, borderline); D11 none found.
Not earned: Q6 (structure map README.md:156-167 but no developer note outside AGENTS.md files); Q7 (limits scattered, no section).

Flags: DOC-OUTSIDE-REPO (README.md:17 Drive APK, CONTENT_SOURCES.md:3, WBS.md:2, MAGMA_MAPPING.md:4 Postman); UNLISTED: demo login in docs (README.md:144); download domain typo README.md:15 vs infra/proxy/jaga.caddy:1; README.md:64-70 'DATA ARSIP/DATA DEMO' labels not found as literals in app.
Strength: Very complete run/deploy/rollback runbooks and an OpenAPI contract that matches the router exactly.   Weakness: README overstates features (earthquake/tsunami/landslide views not built); most of docs/ are pre-build plans.
Confidence: medium   Not verified: D6 and D9 sit on the threshold (grouped licences per row; cargo-audit exceptions counted as a result); Q4 relies on design-level flowcharts; no build or run.
