### tel-iseng (folder 11_theepar__tel-iseng)
Type: git   Parts: backend (Go) + mobile (Flutter/Kotlin) + tools (Python, offline)   Stack: Go net/http + SQLite, Flutter Android   Commit: e07b807 2026-12-13 16:52:40 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16 | P1,P2,P3,P4,P5,P6,P7 | 8 (5 + 5 - 2) | I13: backend/internal/dangerzone/magma.go:28-31 (Map error -> nil zones, no log) -> routing/advisor.go:233 route advice served as normal, warning advisor.go:36 claims MAGMA radius avoided; I16: mobile/lib/core/app_data.dart ~1517 code lines, Dart 49% of own code. P1 routes/api.go:188,191-202; P2 httpx/httpx.go:71-72; P3 httpx.go:30-43 + controllers/route.go:34-97; P4 httpx.go:57-69; P5 234 Go tests/~891 asserts, 173 Dart tests/~803 expects; P6 .github/workflows/ci.yml; P7 api.go:133 /healthz. Deploy: backend/scripts/deploy.ps1 (systemd release of ./cmd/server). |

Flags: PROPRIETARY (Firebase Cloud Messaging, optional push)
Strength: Layered Go backend with strict input decoding, body cap, per-IP and per-device rate limits, security headers, central recover/log middleware, MAGMA token reuse and backoff, and a large test suite run in CI.
Weakness: When the MAGMA snapshot is missing or unreadable, the dynamic volcano danger zones silently drop out of route advice and posko hazard checks. The 1.5k-line AppData god object in the mobile app.
Confidence: medium (I13 is borderline: it fires only when no MAGMA snapshot exists yet or SQLite read fails; upstream fetch failures are logged and stale data is kept)
Not verified: runtime behaviour (static only); exact scc per-file code lines (scc.json has no per-file data, so the count is approximated by non-blank, non-comment lines); history (shallow clone); osv attachment JSON referenced in docs is not in the repo, but docs/HACKATHON.md:38 states the result.
