### Mesosfer (folder 5_Mesosfer-AI__SIGAP)
Type: git   Parts: backend (Rust Axum) + frontend (React/Vite PWA, nginx) + operator scripts   Stack: Rust, TypeScript, Python   Commit: 401461c 2026-12-13 23:35:24 +0700
Aspect: Keberlanjutan dan potensi pengembangan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S3,S4 | 8 | S2 backend/migrations/001_init.sql run at backend/src/storage/postgres.rs:21,235,518; S3 backend/src/main.rs:12-13 (production via docker-compose.yml:22); S4 backend/src/magma/ (client.rs:103,782; auth.rs:338), callers scheduler.rs:59, wms_proxy.rs:106 |

Mistakes checked: K1 no (reports and sites in Postgres at postgres.rs:125,371; the memory fallback is dev-only, and production requires DATABASE_URL at main.rs:12). K2 no (all 5 tables in 001_init.sql). K3 no (status literals only in test modules; the frontend reads status_level from the BFF). K4 no (CPD dup_pct 0.0, 55 TS/JS/Py files; Rust not measured). K5 N/A (MapLibre/OSM/pmtiles/Overpass/Valkey/Postgres only).
Practices not met: S1 (compose has no Postgres, docker-compose.yml:1 "PostgreSQL eksternal"), S5 (no CI), S6 (no dependency bot), S7 (logging only).

Flags: none (no proprietary components)
Strength: Clean MAGMA client module with a startup guard for required production settings, and the schema is applied automatically.
Weakness: Postgres is not in the compose file; there is no CI, no dependency bot and no monitoring.
Confidence: medium (S2 is borderline: one idempotent init SQL with no version table. If ruled as a single schema file, the score is 7).
Not verified: duplication in the Rust backend (outside the CPD languages); git history (shallow clone).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session: CPD rerun with Rust added to the language list; K4 unchanged (no).
- Score now: **8** (M: -; P: S2,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
