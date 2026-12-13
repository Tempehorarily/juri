### Pasuka Rongawi (folder 57_naufalraihans__gladi)
Type: git   Parts: BE (Go/Echo) + FE (SvelteKit, adapter-node)   Stack: Go 1.26, Echo v4, Postgres, SvelteKit/Bun   Commit: a4f4552 2026-12-13 22:41 +0700 (as pulled, shallow)
Aspect: Implementasi (double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence (file:line) |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I16 | P2,P3,P5,P7 | 7 (5 + 4 - 2) | I9: no dependency scan result in README.md or _docs/plan/*. I16: apps/src/routes/insiden/[slug]/+page.svelte = 829 scc code lines; Svelte = 27.9% of own code. P2: auth.go:186-196 Origin check applied at admin.go:198, admin.go:362, auth.go:375, plus SameSite=Lax/HttpOnly session cookie auth.go:126-134 (borderline, see below). P3: typed request structs + bounds game.go:158-214, auth.go:259-292, incidents.go:164-192, BodyLimit app.go:166. P5: 17 test files, 73 Test funcs, about 461 assertions. P7: healthz.go:8 wired app.go:168. |

Deploy config: deploy/compose.yml + deploy/Dockerfile (api CMD server, web node build). deploy/Caddyfile is a self-declared placeholder.
Not counted: P1 (the only rate limit is on register/login, auth.go:63-74); P4 (writeError helper gives a consistent shape, but there is no custom error handler and no logging in the delivery layer); P6 (no CI).
I8 = no: the only HIGH osv hit is @sveltejs/kit GHSA-3r8g-jcqq-3p5j, and kit is in devDependencies, so the rule excludes it. The Go x/net and x/crypto entries have no severity.

Flags: none
Strength: Clean layered Go backend (delivery/usecase/repository/source). It calls MAGMA from the server only, reuses a stored token, sets timeouts everywhere, records failures in source status, validates input thoroughly, and has a solid test suite.
Weakness: No dependency scan in docs, one oversized Svelte page, no general API rate limit, no CI, and no central error logging.
Confidence: medium (P2 and I16 are borderline: the SvelteKit proxy +server.ts:12 drops the Origin header, so the Origin guard works only on the direct /v1 path; the I16 Svelte file is 829 lines including about 150 lines of CSS).
Not verified: live deployment topology (whether Caddy routes /v1 directly), git history (shallow), and runtime behaviour (static review only).
UNLISTED: kit runtime bundled despite being a devDependency; COOKIE_SECURE defaults to false in compose.yml:20; README still says "Fase 1 skeleton"; placeholder Caddyfile; no request logging.
