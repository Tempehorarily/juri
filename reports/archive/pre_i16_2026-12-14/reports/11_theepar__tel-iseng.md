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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 10 -> 10.** Mistakes now: none. Practices now: P1,P2,P3,P4,P5,P6,P7. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: backend (Go, cmd/server 'serve') runs the live app's API; the mobile APK (GitHub release) talks only to it. Deploy: backend/Dockerfile:24-25 ENTRYPOINT /app/server CMD serve + backend/compose.yaml service 'api'; VPS deploy via backend/scripts/deploy.ps1 (backend/README.md:375-391). Both run the same router backend/internal/routes/api.go:188.

- I1: no -> no (same). gitleaks 8 hits: backend/.env.example:7 empty MAGMA_SECRET_KEY placeholder; ranker*.json/training.json hits are SHA-256 data hashes, not credentials. No demo login in README/docs (app uses device-key signing, no email/password login); no hard-coded password/secret in mobile/lib or backend/internal.
- I13: no -> no (same). Old sites: device_identity.dart:57 (public-key cache read -> null fallback) and :71 (cache write) are best-effort side work; api_client.dart:81 awaits pending registration before retire (side work). Data paths checked: magma_feed.dart:422 records failure and marks feed stale:true or rethrows if empty (:433-436); magma_feed.dart:447 rethrows when no cache, else returns cached copy of the same press release; magma_map.dart:161, magma_history.dart:158, hazard_zone_info.dart:56, offline_tiles_io.dart:191, bundled_pack.dart:14 all log via debugPrint. Backend controllers/magma.go:28-31,42-45 log and return 503. No swallow that shows fake/empty data as real.
- P1: yes -> yes (same). backend/internal/routes/api.go:188 limitByIP wraps the whole mux (api.go:191-200, FloodPerIPPerMinute, skips only isCriticalRead); plus per-device limiter on signed routes api.go:113-121 and register per-IP api.go:157-163. Deployed part.
- P2: yes -> yes (same). backend/internal/httpx/httpx.go:71-72 sets X-Content-Type-Options: nosniff and Referrer-Policy: no-referrer on every response (+ Cache-Control no-store for /api/ :73-75); middleware applied at routes/api.go:188 in the deployed server.
- P4: yes -> yes (same). backend/internal/httpx/httpx.go:57-69 central middleware: slog request log (:67) and panic recover -> consistent APIError JSON via httpx.Error (:26-27, :63-66); controllers use httpx.Error + c.Log.Warn (controllers/magma.go:29-30). Applied at routes/api.go:188.


## Juror check after double scoring (14 Dec 2026)
A fresh run found two mistakes the first run missed. Both were confirmed by reading the code:
- I13: backend/internal/dangerzone/magma.go:28-31 returns nil hazard zones with no log when the MAGMA snapshot cannot be read; routing/advisor.go:233 then builds route advice without the MAGMA volcano zones, while advisor.go:36 tells the user that the MAGMA volcano radius is avoided.
- I16: mobile/lib/core/app_data.dart has about 1,517 code lines and Dart is about 49% of own code. The first run misapplied the rule by comparing the file size with 25% of the Dart lines.
**Nilai Implementasi: 10 -> 8.**
