### tel-iseng (folder 11_theepar__tel-iseng)
Type: git   Parts: backend (Go + SQLite), mobile (Flutter/Android), tools (Python, offline)   Stack: Go, Dart/Kotlin, Python   Commit: e07b807 2026-12-13 16:52:40 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S3,S4 | 9 | S1 backend/compose.yaml:2-24 (api + SQLite volume db:/app/var); S2 backend/internal/store/migrations/0001..0014 + store/db.go:39-79; S3 backend/internal/config/config.go:103,115 (SIGNING_KEY required) run at cmd/server/main.go:67, exit main.go:61-62; S4 all MAGMA calls in backend/internal/magma/client.go:98,223-236 |

Mistakes checked: K1 no (SQLite on compose volume, VPS deploy); K2 no (14 numbered migrations); K3 no (status comes from fetched data; only an OpenAPI example literal); K4 no (CPD dup_pct=0.4); K5 no (Firebase FCM optional: main.go:86, build.gradle.kts:47, push_service.dart:39-46; Google Maps hand-off has geo: intent alternative, MainActivity.kt:52).
Practices not earned: S5 (ci.yml is test/lint only; deploy is a manual PowerShell script), S6 (no Dependabot/Renovate), S7 (no metrics/tracing/error tracking).

Flags: PROPRIETARY (Firebase FCM: optional, not counted; Google Maps navigation hand-off: alternative wired, not counted)
Strength: Persistent SQLite with versioned embedded migrations, startup config validation and a single MAGMA client module.   Weakness: No build/deploy pipeline, dependency bot or monitoring.
Confidence: medium   Not verified: S1 is granted with a single-service compose (the only server-side part plus its SQLite volume); the optional Valhalla routing engine is not in compose. Hand-check suggested.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **9** (M: -; P: S1,S2,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
