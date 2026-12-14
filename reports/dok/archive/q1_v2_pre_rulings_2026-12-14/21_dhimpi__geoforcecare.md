### DOA IBU (folder 21_dhimpi__geoforcecare)
Type: git   Parts: crates (Rust core), apps/web (Laravel Rust + Inertia React), ml (Python gRPC), android (Kotlin), apps/site (static)   Stack: Rust, TypeScript/React, Python, Kotlin   Commit: b8b7f37 2026-12-13 20:37:19 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8,D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 7 (5 + 5 - 3) | D8 android/README.md:67 `just android-vectors` (no such recipe in justfile); D10 docs/ARCHITECTURE.md:46 `POST /api/v1/booking/check` vs apps/web/src/routes/api.rs:25 `/v1/gfc/booking/check`, docs/ARCHITECTURE.md:105 "android/ belum dibuat" vs android/app/src/main, apps/README.md:3 "apps/web belum dibuat", apps/site/README.md:5 port 8001 vs apps/web/.env.example:5 / deploy/.env.example:34 port 8000; D11 docs/SECURITY.md:125 `[ISI KONTAK TIM]`, docs/AI_ASSISTANTS.md:179-220 `[ISI]`. Q1 docs/LAPORAN.md:126-133; Q2 docs/contracts/api.md:28-147 + apps/web/openapi.yaml; Q3 deploy/README.md:19-59, deploy/cloudflare-tunnel.md; Q4 docs/LAPORAN.md:152-210; Q6 android/README.md:41-50 + apps/web/README.md:27-56; Q7 README.md:154-161, docs/LAPORAN.md:295-302 |

D1-D6 and D9 are not mistakes. README.md:19-58 gives the name, problem and features. Install and run steps exist for every part: README.md:113-123, deploy/README.md:27-36, android/README.md:25-37, ml/README.md:27-34 and apps/site/README.md:9-12. The env templates are pointed to from the docs. MAGMA usage is in README.md:60-90. The architecture is in docs/ARCHITECTURE.md. docs/THIRD_PARTY.md covers about 98% of the direct runtime dependencies with all four fields. Scan results are in docs/audits/README.md:25-30.

Flags: DOC-OUTSIDE-REPO (the MAGMA Postman docs and the demo URLs are linked but were not followed). UNLISTED: apps/web/README.md:76-111 is the unmodified Laravel template; README.md:152 sends the jury to CLAUDE.md, which is an AI-assistant file.
Strength: A large, mostly accurate set of docs with a component list that matches the manifests, a full API contract, a deploy guide and step-by-step user flows for each interface.
Weakness: Status statements from earlier sprint days were never updated (android/apps/web "not built yet", old endpoint paths, port 8001). Placeholders are left in SECURITY.md and AI_ASSISTANTS.md.
Confidence: high   Not verified: docs/LAPORAN.docx and docs/audits/laporan.docx (Word files) were not read. Long secondary docs (DESIGN.md, PROTOCOL.md, the trust-ledger audit) were only skimmed for claims. The external links were not followed.
