### GEDONG SQUAD (folder 65_drive)
Type: drive (zip with .git)   Parts: api (Go) / web (Next.js) / ml (Python FastAPI) / deploy (Compose + Caddy)   Stack: Go chi+pgx, Next.js 15, FastAPI, PostgreSQL/PostGIS, Redis   Commit: drive/zip (HEAD 4d3a80b 2026-12-13)
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 6 (5 + 5 - 4) | D6 docs/komponen.md:10,25,37,47 (name+licence only, no version/source); D8 docs/admin/demo-script.md:106 `-run TestAdminAudit` matches no test, deploy/README.md:25 `/tmp/0001_init.sql` not mounted; D10 README.md:94 Go 1.23+ vs go.mod:3 go 1.25.0, README.md:56 + komponen.md:20 MapLibre not in web deps (SVG map), apps/web/README.md:23 src/hooks/ missing, panduan-demo.md:32 vs demo-script.md:24-26; D11 panduan-demo.md:63,66 docs/demo/ missing. Q1 README.md:45-52; Q2 packages/contracts/openapi.yaml + apps/ml/README.md:29-36; Q3 deploy/README.md:35-54; Q4 docs/admin/demo-script.md:33-87; Q6 README.md:65-88 + apps/api/README.md:26-39; Q7 docs/simulasi/README.md:94-106 |

Flags: UNLISTED (demo login in docs: docs/admin/demo-script.md:24-26; the Drive-folder docx section 9 publishes production logins, values not copied)
Strength: Very complete doc set: quickstart per part, env templates, deploy guide, OpenAPI contract, dependency scan results, per-module READMEs and known limitations.
Weakness: Accuracy slips (Go version, MapLibre/sqlc claims, missing src/hooks, non-existent test name) and a component list with no versions or sources.
Confidence: medium   Not verified: Dokumentasi_Aplikasi_RANTARA.docx next to the zip in the Drive folder is outside SCAN_DIRS and not scored (it would not change the score: its component table also lacks versions; it adds another platform/port contradiction); second_brain/ (~150 process notes) treated as plans/logs and only listed; nothing run.
