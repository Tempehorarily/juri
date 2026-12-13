### Satu Tambah Satu Sama Dengan Tiga (folder 60_Elnathz__JagaMobileApp)
Type: git   Parts: BE (Rust axum) + Mobile (Flutter) + static download page + infra   Stack: Rust/sqlx/PostgreSQL, Flutter/drift   Commit: 415f021 2026-12-14 00:16:35 +0700
Aspect: Implementasi   Row 60 / live row 59

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I15,I16 | P2,P3,P4,P5,P6,P7 | 8 (5 + 5 - 2) | I15 services/backend/src/api/roster.rs:763-823 (scope rules + inline SQL in handler; api/*.rs 45-74 sqlx::query each, no repository layer); I16 apps/mobile/lib/app/state/app_controller.dart 3327 code lines (also api/sync.rs 3322); P2 infra/proxy/jaga.caddy:11-17 (+ scripts/preflight.sh:207 alias jaga-api, android-apk.yml:34); P3 roster.rs:763-792, lib.rs:68-70; P4 main.rs:17-20, lib.rs:232, error.rs:46-111; P5 backend tests 71 cases/~1504 asserts, Flutter 357 cases/~2044 expects; P6 .github/workflows/backend.yml:106-129; P7 lib.rs:209-210, health.rs:22-75 |

Not counted: P1 (only the login limiter, auth/rate_limit.rs:14-40). I1 no: the README.md:144 seed password is the local fixture default only (seed.rs:22-25). Production needs a random 64-hex DEMO_SEED_PASSWORD (scripts/preflight.sh:29-30). I9 no (borderline): docs/RELEASE_AND_ROLLBACK.md:12 lists the cargo audit advisories found, but there is no Flutter scan.
UNLISTED: fixture seed password and demo usernames in the README; the deployed compose runs MAGMA_MODE=fixture (docker-compose.prod.yml:85); the error envelope request_id is a fresh UUID, not the x-request-id.

Flags: none
Strength: Strong engineering. The MAGMA adapter is server-side only, with timeouts, full 401/403/429 handling and an encrypted token. There are extensive tests on both parts, CI with fmt/clippy/audit/test, a hardened non-root read-only container and health/ready checks.
Weakness: Very large files (3.3k-line app controller and handler modules). Domain SQL and business rules live directly in the axum handlers. No general API rate limit.
Confidence: medium (I15 and I9 are judgement calls; P2 depends on jaga.caddy being the config loaded into the shared Pulih Caddy)
Not verified: whether jaga.caddy is the config actually loaded on the VPS (it is installed outside the repo scripts); the live app was not visited; history was not checked (shallow clone); tests were not run.
