### GEDONG SQUAD (folder 65_drive)
Type: drive (zip, contains .git) + docx   Parts: web (Next.js), api (Go), ml (Python FastAPI)   Stack: Next.js 15 / Go chi+pgx / FastAPI, Postgres+PostGIS, Redis, Docker Compose + Caddy   Commit: 4d3a80b 2026-12-13 13:39 +0700 (from zip .git)
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 6 (5 + 5 - 4) | D6 docs/komponen.md:10-53 name+licence only, docx §8 versions "perlu diisi" (0/20 deps complete); D8 docs/admin/demo-script.md:106 `-run TestAdminAudit` (no such test), deploy/README.md:25 `/tmp/0001_init.sql` not mounted; D10 README.md:94 "Go 1.23+" vs go.mod:3 `go 1.25.0`, README.md:56 MapLibre not in apps/web/package.json, apps/web/README.md:23 `src/hooks/` missing, docs/atribusi.md:66 nonexistent test names, docx ports 8085/3010 + systemd vs README.md:61 Compose + config.go:63 :8080; D11 docs/panduan-demo.md:63,66 `docs/demo/` missing. Q1 README.md:45-52; Q2 packages/contracts/openapi.yaml + docs/admin/audit-viewer.md:13-62; Q3 deploy/README.md:35-54; Q4 docs/admin/demo-script.md:32-89; Q6 README.md:67-85 + apps/api/README.md:26-39; Q7 docs/simulasi/README.md:94-106 |

Flags: DOC-OUTSIDE-REPO (docx links to deployed site and GitHub); UNLISTED (demo login in docs: docs/admin/demo-script.md:22-26 and Dokumentasi_Aplikasi_RANTARA.docx §9.2; values not copied)
Strength: Very full docs: README with quickstart, per-module READMEs, OpenAPI contract, deploy guide, a dependency-audit report with results, and a known-limits section.
Weakness: Many claims have drifted from the code (Go version, MapLibre/sqlc, src/hooks, test names, deployed ports and platform), and the component list has no versions or sources.
Confidence: medium   Not verified: whether the published demo passwords work (not tried); the large plan/second_brain docs were treated as plans and not checked for accuracy; the docx was read as plain text (it has no images).
