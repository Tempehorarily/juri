### Handaru ga mau jadi ketua (folder 48_HandaruAs__GeoTemu)
Type: git   Parts: backend (Go/Gin), frontend (React/Vite), ml (Python/FastAPI)   Stack: Go + React + Python   Commit: 68c4ce7 2026-12-13 22:21:05 +0700
Aspect: Implementasi (live row 47)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I13,I15,I19 | P1,P3,P4,P5,P7 | 6 | see below |

Mistakes:
- I1: README.md:139-140 ("Akun demo") lists the real, working coordinator and volunteer logins (email + password) for the live app. The values are not copied here. The gitleaks hit in platform_test.go:14 is a test fixture and does not count.
- I13: backend/internal/routing/routing.go:284-303 `exposure()`: every error (marshal, request, HTTP, status/decode) is a bare `return` with no log. The comment says this is deliberate, but the strict rule still counts it.
- I15: backend/internal/operations/handler.go:101-107 and 600-700 (plus tasks_manage.go) put raw SQL and business rules for incidents, tasks and road reports inside gin handlers, with no repository/service layer. routing.go:182-212 does the same. The other modules (user, posko, volunteer, access) are properly layered.
- I19: ml/requirements.txt:1-4 has only range pins and no lockfile. The ML service is a runtime dependency of the backend (routing.go:72-83 calls `/score` and `/route-exposure`).

Practices:
- P1: cmd/server/main.go:58, `RateLimit(20,40)` per IP on the whole /api group (platform/ratelimit.go:124), plus stricter limits on auth.
- P3: platform/request.go:159 strict JSON decoding (64 KB, unknown fields rejected), per-module validate.go, pydantic bounds in ml/main.py:18-28.
- P4: platform/response.go uniform error envelope, `log.Printf` at error sites, gin Logger and Recovery.
- P5: 167 Go test funcs with about 594 `t.Error`/`t.Fatal` calls, plus 8 node tests with 26 asserts.
- P7: cmd/server/main.go:65, `/api/health` with a DB ping.
- Not given: P2 (only `nosniff` on the photo endpoint, handler.go:799; nginx config is not in the repo) and P6 (no CI).

Flags: CRITICAL-SECURITY (demo passwords committed in README), PROPRIETARY (GSAP non-OSI licence, disclosed; EOX imagery)
UNLISTED: the README claims passwords are not in the repo right under the table that lists them; the govulncheck row is a placeholder "[ISI: ...]"; GEOTEMU_ML_URL is missing from .env.example; bulletin.go:104-125 holds a mutex across a network fetch; there are two separate MAGMA client paths with duplicated config; bulletin.go:152 uses `/public/geohazard/my-location`, which the README endpoint list does not include (for the API juror); mockGeoTemu.js:20 has hard-coded MAGMA data that is never used.
Strength: well-layered Go backend with strict input validation, content-sniffed size-limited uploads, a general rate limit, timeouts on every outbound call, and an extensive test suite.
Weakness: real demo credentials committed in the README; the operations module mixes SQL with handlers; the ML part is unpinned; a silent error path in route exposure.
Confidence: medium (I1 counts README demo logins as a committed credential, and I15 is a partial-layering judgment; without either the score would be 7)
Not verified: git history (shallow clone), deployed nginx headers, whether the demo passwords still work, and the scc per-file code lines for GeoMapCanvas.jsx (raw lines are already under the 25% threshold).
