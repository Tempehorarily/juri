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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 6 -> 7.** Mistakes now: I1,I15,I19. Practices now: P1,P3,P4,P5,P7. Flags: CRITICAL-SECURITY,PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Go backend (backend/cmd/server) behind nginx plus static frontend/dist. No deploy config file in repo; README.md:93 'VPS Ubuntu 24.04, nginx, Let's Encrypt, systemd' and README.md:125-127 'frontend/dist disajikan nginx, /api/ diteruskan ke 127.0.0.1:8080', backend run with APP_ENV=production. nginx config itself not in repo. The ml FastAPI is called by the backend (routing) but is not the public API.

- I1: yes -> yes (same). README.md:139-140 'Akun demo' table publishes real working coordinator and volunteer email + password for the live app (README.md:134 points to https://geotemu.my.id); kind: demo login, values redacted (Geot...). gitleaks hit backend/internal/platform/platform_test.go:14 is a test JWT fixture (not counted).
- I13: yes -> no (changed). Old site backend/internal/routing/routing.go:284-303 exposure(): silent returns, but it is optional enrichment: on failure routes[i].Exposure stays nil (honest 'unknown', comment routing.go:273-274), byExposure (routing.go:325-338) falls back to distance order, and the frontend RouteRecommendation.jsx:86-97 does not render exposure at all; no fake/empty data reaches the user. frontend AnimatedMapScale.js:26 is UI animation cleanup. App.jsx:178 session-restore catch clears token (user sees logged-out state, not fake data). apiClient.js:27/40 and RouteRecommendation.jsx:33 json().catch(()=>null) are followed by a thrown error on non-OK (apiClient.js:28-29, RouteRecommendation.jsx:34) shown to the user (RouteRecommendation.jsx:87). magma/areas.go:26-28 fallback logs. No other silent data-path swallow found.
- P1: yes -> yes (same). backend/cmd/server/main.go:58 api := r.Group("/api", platform.RateLimit(20, 40)) covers all API routes of the deployed backend (per-IP limiter platform/ratelimit.go:60-75 returns 429 + Retry-After); stricter limiter on login/register additionally.
- P2: no -> no (same). No general security headers or CSRF in backend app code: only Cache-Control no-store on some handlers (posko/handler.go:47 etc.) and X-Content-Type-Options on the photo endpoint only (operations/handler.go:799). No CSP meta in frontend/index.html. nginx config (where headers might be set) is not in the repo.
- P4: yes -> yes (same). Central consistent error responses: backend/internal/platform/response.go:24-58 Fail/FailFields/BadRequest/Internal ({error:{code,message}}) used by all handler modules (9 files); gin.Default() Logger + Recovery middleware (cmd/server/main.go:40); log.Printf at error sites (e.g. operations/handler.go:104, magma/areas.go:27).


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. backend/internal/operations/handler.go has 878 code lines and Go is 65% of own code, so I16 = yes. **Nilai Implementasi: 7 -> 6.**
