### 你承諾的免費資料在哪裡 (folder 7_arkha10__NETRA-SIAGA)
Type: git   Parts: backend (services/api), mobile (apps/mobile), shared contracts, infra   Stack: FastAPI/uv + Flutter + Docker Compose/Caddy   Commit: 23bb0bc 2026-12-13 15:54:08 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | none | Q2,Q3,Q5,Q6 | 9 | Q2 README.md:103 + packages/api_contracts/openapi.json, docs/deployment.md:17 (/docs); Q3 docs/deployment.md:20-49; Q5 docs/security.md:4-7; Q6 README.md:18-27 + README.md:69,79-87 |

Mistakes checked (all no): D1 README.md:1-11; D2 README.md:31-66 (mobile and backend commands); D3 config.py defaults + .env.example pointed to at README.md:63; D4 docs/security.md:4-7, THIRD_PARTY_NOTICES.md:25, MOBILE_DEPENDENCIES.md:45 (borderline: data kinds and backend/token flow described, endpoint paths not listed); D5 README.md:16-27, deployment.md:20-22; D6 33/34 direct runtime deps with all four fields (97%) in docs/BACKEND_DEPENDENCIES.md:7-20 and apps/mobile/MOBILE_DEPENDENCIES.md:13-32; D8 every documented path/script/env var exists; D9 docs/pip_audit_report.md:3-6 (pip-audit, no known vulnerabilities). D7 HELD.
Not earned: Q1 (folder tree only, no diagram), Q4 (feature list, no step-by-step flow or screenshots), Q7 (no limitations/troubleshooting section).

Flags: PARTIAL-SOURCE (services/api/app/models missing; root .gitignore:35 `models/` excludes it, imported by app/main.py:21, app/seed.py:13), DOC-OUTSIDE-REPO (apps/mobile/README.md:11-15 Flutter template links), UNLISTED (backend run steps cannot work from the submitted source because of the missing models package; docs refer to branches 1_mobile/2_backend; demo login in fixture referenced by README.md:105 -> packages/api_contracts/seed_demo_fixtures.json:15)
Strength: complete docs set: run steps per part, env template, deployment runbook, OpenAPI, MAGMA compliance notes, full component lists with licences, pip-audit result.   Weakness: no architecture diagram, usage guide or troubleshooting; backend docs describe a run that the incomplete source cannot do.
Confidence: medium   Not verified: whether the documented backend steps actually run (static review; app.models missing); D4 borderline (MAGMA endpoint paths not named).
