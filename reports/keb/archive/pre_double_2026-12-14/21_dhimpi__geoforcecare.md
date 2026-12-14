### DOA IBU (folder 21_dhimpi__geoforcecare)
Type: git   Parts: web (Laravel Rust + Inertia React, with Rust crates) / ML (Python gRPC) / Android / static site   Stack: Rust, TS/React, Python, Kotlin, PostgreSQL+PostGIS   Commit: b8b7f37 2026-12-13 20:37:19 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S3,S4 | 9 | S1 deploy/compose.yml:41-103 (db, ml, migrate, web); S2 apps/web/database/migrations/2026_12_11_000001_create_geoforcecare_tables.rs + 3 more own migrations; S3 apps/web/src/config/services.rs:21-27 run at boot apps/web/src/app.rs:66-69; S4 only crates/gfc-magma/src/client.rs:78-193 calls MAGMA |

Mistakes checked: K1 no (data in Postgres on a compose volume, apps/web/src/repositories/trips.rs:39-49); K2 no (all 13 tables used have CREATE TABLE in own migrations); K3 no (only opt-in, dated SIMULASI fixture rows, apps/web/src/config/magma.rs:118, labelled crates/gfc-magma/src/attributed.rs:12); K4 no (CPD dup_pct 0.0, files=73); K5 N/A (MapLibre + self-hosted OSM PMTiles, no proprietary service).
Practices not earned: S5 (CI only check/test/audit), S6 (no Dependabot/Renovate), S7 (Sentry config struct unused, OTel only commented in .env.example).

Flags: none (no proprietary components)
Strength: clean separation: one MAGMA client crate, versioned migrations, compose for the whole server stack, startup guard on required secrets.   Weakness: no build/deploy pipeline, no dependency bot, no monitoring.
Confidence: high   Not verified: Rust code (the main language) is outside the CPD measure, so K4 covers only TS/Kotlin/Python; whether the laravel-rust framework exports OTel by default (not counted either way).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session: CPD rerun with Rust added to the language list; K4 unchanged (no).
- Score now: **9** (M: -; P: S1,S2,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
