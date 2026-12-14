### Satu Tambah Satu Sama Dengan Tiga (folder 60_Elnathz__JagaMobileApp)
Type: git   Parts: backend (Rust axum + sqlx + PostgreSQL, docker compose on VPS), mobile (Flutter APK), web (static download page, nginx)   Stack: Rust, Flutter/Dart, PostgreSQL, flutter_map + OSM   Commit: 415f021 2026-12-14 00:16:35 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S3,S4,S5 | 10 | S1: infra/docker-compose.prod.yml:16-108 (db + migrate + api, postgres volume). S2: services/backend/migrations/0001_init_core.sql ... 0011 (11 numbered sqlx migrations), run at services/backend/src/main.rs:42,57. S3: services/backend/src/config.rs:126 (MissingEnv DATABASE_URL), run at main.rs:47 `Config::from_env()?`. S4: all MAGMA calls in services/backend/src/magma/live.rs (endpoint_url :199, used :274, :314, :484, GET :778); no other caller. S5: .github/workflows/android-apk.yml:34-35 (release APK + upload-artifact), backend-release.yml:91,120 (docker push, SSH deploy). K1 no: data in Postgres with volume. K2 no: CREATE TABLE in migrations for every table queried. K3 no: fixture reports carry no level and are labelled SIMULASI. K4 no: CPD dup_pct=1.0. K5 N/A: OSM tiles, no Firebase/FCM, OSS backend deps. |

Flags: none (no proprietary runtime component found; Google ML Kit inside mobile_scanner treated as an on-device platform SDK, see Not verified)
Strength: Production-style setup: compose with Postgres, versioned migrations, config validated at startup, one MAGMA client module, CI that builds the APK and deploys the backend image.
Weakness: No dependency bot and no metrics/error tracking; production compose runs MAGMA_MODE=fixture, so the deployed app serves labelled simulation data rather than live MAGMA.
Confidence: high   Not verified: Rust backend (~32.7k lines) is outside CPD (no lexer), so K4 measures only Dart/JS; 5 Dart files skipped by the CPD lexer. ML Kit (mobile_scanner) left out of K5 as a platform SDK; if the juror counts it, no specific OSS alternative is named in-repo (docs/LICENSES.md:11 only says "Verify OSS compliance or open-source fallback"), and K5 would become yes (score 9).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session: CPD rerun with Rust added to the language list; K4 unchanged (no).
- Score now: **10** (M: -; P: S1,S2,S3,S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
