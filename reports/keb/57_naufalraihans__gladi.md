### Pasuka Rongawi (folder 57_naufalraihans__gladi)
Type: git   Parts: BE (Go/Echo + Postgres), FE (SvelteKit node server with /v1 proxy)   Stack: Go, TypeScript/Svelte, PostgreSQL 16, docker compose   Commit: a4f4552 2026-12-13 22:41:56 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S4 | 8 | S1 gladiMagma/deploy/compose.yml:22-56 (db + api + web); S2 backend/internal/database/migrations/000001..000005 *.up/down.sql + migrate.go:15-60; S4 backend/internal/source/magma.go:360,448 (only MAGMA caller) |

- K1 no: user data in Postgres (repository/auth.go, postgres.go), db on a named volume (compose.yml:35-36); localStorage only per-browser prototype state.
- K2 no: all queried tables are created in migrations 000001_init.up.sql:3-90 and 000005_auth_settings.up.sql:8-47.
- K3 no: no volcano status literals; level comes from ingested MAGMA data (usecase/scenario_volcano.go:173-193). apps/src/lib/fixture.ts is a labelled earthquake prototype fixture.
- K4 no: CPD `files=41 measured_lines=9733 duplications=2 dup_lines=124 dup_pct=1.3` (top: cmd/magmaimport/main.go:190 ~ cmd/seedvolcano/main.go:92).
- K5 N/A: no proprietary component (Leaflet + OSM tiles; MAGMA/BMKG public feeds; AI is a generic OpenAI-compatible endpoint with a configurable base URL, optional at cmd/server/main.go:54).
- S3 no (config.go:52-81 defaults only, features skipped when unset); S5 no (no CI); S6 no (no Dependabot/Renovate); S7 no (no metrics/tracing/error tracking).

Flags: none (no proprietary family)
Strength: one compose file brings up db, API and web with versioned SQL migrations, and all MAGMA calls go through one client.   Weakness: no startup config validation, no CI build/deploy, no dependency bot or monitoring.
Confidence: high   Not verified: whether the web image builds from a clean checkout (it copies a locally pre-built apps/build); dev seed tools read a _docs/fixtures/magma snapshot that is not in the repo.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **8** (M: -; P: S1,S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
