### bu ika tolong acc susulan uas kami bu (folder 64_ayamedayoo__gethok-tular)
Type: git   Parts: backend (FastAPI), frontend (React/Vite), IoT mesh gateway + firmware   Stack: Python 3.12 / TypeScript   Commit: 4de0120 2026-12-13 23:51:08 +0700
Row: 64 (live 63)   App URL: gethok-tular.vercel.app (no scheme)   Source: https://github.com/ayamedayoo/gethok-tular
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I14,I16 | P1,P2,P3,P4,P5,P6,P7 | 7 | see below |

Mistakes:
- I13: backend/app/kanal/service.py:114-115 `except MagmaUnavailable: return None` with no log; kanal/service.py:152-154 then replies "Nama gunung tidak dikenal" by SMS/WA when MAGMA is down. Also api/public.py:128-130 broad except (no log) returns `official_zone: null`, so the zone is hidden silently.
- I14: backend/app/magma/service.py:53,57-61 reads MAGMA keys directly (`g["name"]`, `grp["level"]`, `v["ga_code"]`) with no shape check and no generic handler, so a missing key gives a 500; magma/client.py:316-317 `body["token"]`; alerts/normalize.py:49-58.
- I16: frontend/src/pages/ops/SainsPages.tsx has 1016 scc code lines (6 pages in one file); TypeScript is about 53% of own code.

Practices:
- P1: core/ratelimit.py:15 default 60/minute + main.py:66-67 SlowAPIMiddleware on all routes. Backend runs on Railway from backend/Dockerfile (README.md:8; no railway.json).
- P2: main.py:26-32,72-79 security headers (CSP, XFO DENY, nosniff, Referrer-Policy) on every response.
- P3: pydantic models with extra=forbid (kanal/routes.py:112-117, evac/routes.py:632-635) and Query/Form bounds.
- P4: core/logging.py JSON logger with masking (main.py:61) + central handlers main.py:81-99.
- P5: 220 pytest cases / 862 asserts; 105 vitest cases / 296 expect().
- P6: .github/workflows/ci.yml runs ruff, pytest, eslint, vitest, pip-audit, npm audit, gitleaks and Playwright.
- P7: api/public.py:54 /api/public/health, used by Dockerfile HEALTHCHECK.

Clean: no secrets (gitleaks 0), osv 0, all uploads/admin behind JWT roles, upload type+size checks, timeouts on every backend httpx call, MAGMA only server-side (WMS proxied), dependency scan in docs/SECURITY_SCAN.md, pinned deps + package-lock.
Unlisted: no generic Exception handler (default 500 body); the frontend fetch to its own backend has no timeout; iot gateway `pypubsub>=4.0`.
Flags: PROPRIETARY (optional WhatsApp Cloud API, backend/app/kanal/kirim.py:66; the SMS Gateway for Android is documented as the open alternative)
Strength: Mature backend: endpoint whitelist, quota/token guard, stale-cache fallback, rate limit, headers, roles, and many tests running in CI.   Weakness: Direct key access on MAGMA payloads, two silent MAGMA-failure paths, and one 1000-line UI page file.
Confidence: medium (I13 and I14 are judgement calls on a strong codebase; the other items are clear)   Not verified: whether the Vercel deploy runs in live mode against the Railway backend (env not in repo); I6 (no scheme in sheet); the firmware's runtime behaviour.
