### GEDONG SQUAD (folder 65_drive)
Type: drive/zip (rantara.zip, contains .git)   Parts: api (Go) + web (Next.js) + ml (FastAPI), Postgres/PostGIS + Redis   Stack: Go chi/pgx, Next.js 15, Python FastAPI   Commit: 4d3a80b 2026-12-13 13:39:17 +0700 (from .git in zip)
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S3,S4 | 9 | S1 deploy/docker-compose.yml:4,21,33,71,81,94 (postgres, redis, api, ml, web, caddy); S2 db/migrations/0001_init.sql..0008_action_workflow_notify.sql (package.json:19 golang-migrate); S3 apps/api/internal/config/config.go:66-67 + cmd/api/main.go:40-44 (exit on missing DATABASE_URL); S4 apps/api/internal/magma/adapter.go:703,922, auth_stakeholder.go:97 only |

Mistakes checked: K1 no (Postgres; uploads on compose volume `uploads`, evidence.go:198); K2 no (all queried tables created in db/migrations); K3 no (seed status db/seeds/0001_demo.sql:107 replaced by MAGMA scheduler, store/magma.go:539, overview reads latest by fetched_at, store/overview.go:50-55); K4 no (dup_pct 0.8); K5 N/A (no proprietary component: Ollama, VAPID web push, SMTP, all configurable).
Practices not earned: S5 (ci.yml is test/vet/`go build ./...` only, no artefact or deploy), S6 (no Dependabot/Renovate), S7 (internal/obs is a README placeholder only).

Flags: none (no proprietary families found)
Strength: full compose stack with DB, numbered migrations, startup config check and one MAGMA adapter package.   Weakness: no build/deploy pipeline, no dependency bot, no monitoring.
Confidence: medium   Not verified: S4 borderline: a dead default MAGMA tester (integration/testhook.go:122) is replaced at startup (main.go:192); MAGMA image proxy outside the package (geohazard_proxy.go:248, BORDERLINE-S4-ASSET). If S4 is read strictly, the score is 8. The .docx next to the zip was not read.
