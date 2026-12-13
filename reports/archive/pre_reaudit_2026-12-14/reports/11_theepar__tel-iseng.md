### tel-iseng (folder 11_theepar__tel-iseng)
Type: git   Parts: BE (Go) + mobile (Flutter/Kotlin) + tools (Python)   Stack: Go net/http + SQLite, Flutter Android, Python data tools   Commit: e07b807 2026-12-13 16:52:40 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P1,P2,P3,P4,P5,P6,P7 | 10 (5 + 5 - 0) | P1 routes/api.go:113-121,157,188 rate limiters; P2 httpx/httpx.go:71-72 nosniff/Referrer-Policy; P3 httpx.go:32 strict typed decode + community/shelter.go:119-123 bounds; P4 httpx.go:57-79 slog + recover -> JSON error; P5 Go 234 tests/891 asserts, Dart 173/803, Py 511; P6 .github/workflows/ci.yml:31-52; P7 routes/api.go:133 /healthz |

Mistake checks (all "no"): gitleaks hits are an empty .env.example value and SHA-256 data hashes in ranker JSON (I1); MAGMA only server side, magma/client.go with 20s timeout, 401/429 handling, token cache (I7, I11, I12); osv 0 vulns (I8); docs/HACKATHON.md:27,38-44 states OSV result (I9); semgrep 10 ERROR hits are raw SQL in offline tools using constant table names (I10, false positive); backend URL overridable via --dart-define (I18); go.sum/pubspec.lock/pinned requirements (I19); no junk committed (I17); largest file 1634 lines, well below 25% of Dart (I16).

Flags: PROPRIETARY (Firebase Cloud Messaging, optional: on only when FCM_PROJECT_ID / google-services.json exist; no approval documented in repo)
Unlisted: CORS `*` (no credentials) httpx/cors.go:14; one widget calls the API directly (history/presentation/hazard_zone_info.dart:47); OSV attachment named in docs not in repo.
Strength: layered Go backend with device-signature auth, per-route rate limits, strict input decode, careful MAGMA client (timeouts, token reuse, 429 backoff), large real test suites run in CI.
Weakness: very large Flutter screens (1000-1600 lines) and some API use from the UI layer; no recorded scan artefact in the repo.
Confidence: high   Not verified: runtime behaviour (static review only), per-file scc code lines (scc.json had no per-file data; raw lines used, far below threshold), Google Doc submission document not read.
