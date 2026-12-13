### GEDONG SQUAD (folder 65_drive)
Type: drive/zip (rantara.zip, contains .git)   Parts: Go API + Next.js web + Python ML   Stack: Go (chi, pgx, Redis), Next.js 15/TS, FastAPI   Commit: 4d3a80b 2026-12-13 13:39 +0700 (from zip's .git)
Aspect: Implementasi (row 65, live row 64)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I8,I16,I17,I19 | P2,P3,P4,P5,P6,P7 | 5 (5 + 5 - 5) | I1 docs/admin/demo-script.md:24-26 (demo emails + non-placeholder passwords, admin email = seeded user db/seeds/0001_demo.sql:195); I8 osv apps/api/go.mod pgx/v5 5.7.1 GHSA-9jj7-4m8r-rfcm CRITICAL, x/crypto 0.27.0 GHSA-v778-237x-gjrc CRITICAL (direct); I16 apps/api/internal/magma/adapter.go ~1069 code lines, Go ~66% of own code; I17 zip ships node_modules (587 MB, .exe/.dll), apps/web/.next (148 MB), .turbo logs, .pytest_cache; I19 apps/ml/pyproject.toml only >= ranges, no lock, ml is a runtime service in deploy/docker-compose.yml. P2 middleware.go:93-100 + router.go:56, deploy/Caddyfile:24-31; P3 query.go:28-77 used by volcanoes.go:40 etc., action_workflow.go:454-455, ml main.py:11-13; P4 main.go:31-34 slog + middleware.go:32-46 Recover + AccessLog router.go:54-55; P5 Go 180 tests / 908 assertions, vitest 31/92, pytest 4/8; P6 .github/workflows/ci.yml; P7 router.go:59 /healthz, :63 /readyz |

Not counted: P1 (RateLimit ratelimit.go:21 only on login, geohazard proxy, scenario, extract, admin tests: router.go:113,133-146,165-166; general read API /overview, /volcanoes, /reports, /rantai, /actions unlimited; borderline). I3/I4 no: all /admin and upload routes behind RequirePerm (router.go:128,148-174). I7 no: browser only calls own API. I12 no: all server outbound calls have timeouts (ssrf.go:245-284 etc.).

Flags: CRITICAL-SECURITY (I1: demo login published in docs/admin/demo-script.md:24-26)
Unlisted: AI-tool files (.agents/, CLAUDE.md, .cursorrules, .windsurfrules); docs/audit-dependensi.md claims Go clean while osv finds critical; docs/panduan-demo.md:32 says passwords are never in the repo (contradiction); README links docs/superpowers/ (absent); browser fetch to own API without timeout (web/src/lib/api.ts:22).
Strength: Well-layered Go backend (handlers / domain / store / MAGMA adapter) with SSRF-safe clients, timeouts, RBAC on every admin route, health/ready probes, many real tests and CI.
Weakness: Shipped zip full of node_modules and .next build output, critical CVEs in direct Go deps, demo passwords in docs, unpinned Python service.
Confidence: medium   Not verified: whether the published demo passwords work on the live app (check against the Google Form logins); per-file scc code lines (approximated, large margin); Dokumentasi_Aplikasi_RANTARA.docx not read (outside scan dir); P1 is borderline (selected routes limited, general API not).
