### Scott Pilgrim vs. My GPA (folder 38_fadhilr2__magma_api_hack)
Type: git   Parts: backend (Python/FastAPI) + frontend (React/TS, served by backend)   Stack: Python 3.12 FastAPI, SQLModel/SQLite, httpx, APScheduler; React 19 + Vite   Commit: c1e0605 2026-12-13 20:58:26 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I3,I13,I14 | P2,P3,P4,P5,P7 | 7 | I3: backend/app/api/routes_auth.py:174-184 + auth/service.py:176-183 passwordless demo-login as operator/coordinator, always on (README.md:193 says deliberate for judging); I13: backend/app/localise/area.py:102 `except MagmaError: provinces = []` without log (also token_store.py:221, frontend/src/api/client.ts:54); I14: backend/app/hazards/volcano.py:62 `int(e["level"])` on unchecked response, localise/area.py:107, hazards/ground_movement.py:118-119. P2: security_headers.py:10-29 + CSRF deps.py:20-24; P3: Pydantic models with bounds (routes_config.py:21-38 etc.); P4: main.py:42 logging + api/errors.py:13-43 handlers; P5: 15 test files, 206 cases, ~639 asserts on own code; P7: routes_health.py:99 (login required). |

Not deducted: I1 (gitleaks hit is prose in backend_architecture.md:125), I8 (osv 0 hits over uv.lock + package-lock), I9 (docs/SECURITY-SCAN.md), I12 (httpx timeouts 10s/8s), I19 (uv.lock, package-lock, `uv sync --frozen`). Missing practices: P1 (rate limits only on failed login and public receipt page), P6 (no CI).

Flags: CRITICAL-SECURITY (open demo-login hands privileged roles to anyone; deliberate for judging, not env-gated; juror to decide whether I3 should stand)
Strength: Clean layered backend (single MAGMA client with timeout, retry, cache, budget, encrypted token), strict Pydantic validation, security headers + CSRF, 206 real tests.
Weakness: Unconditional passwordless privileged login; a few unchecked MAGMA response shapes and one silent MAGMA-error fallback.
Confidence: medium (I3 and I14 are judgement calls; if I3 is dropped the score is 8)   Not verified: git history (shallow), runtime behaviour, whether demo-login is disabled in any other deployment.
UNLISTED: demo-login bypasses the login limiter; health endpoint needs login; in-memory limiters valid only for one worker; container runs as root.


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 7 -> 8.** Mistakes now: I3,I14. Practices now: P2,P3,P4,P5,P7. Flags: CRITICAL-SECURITY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Single Railway service: railway.toml:5-6 builder DOCKERFILE, dockerfilePath 'Dockerfile'; Dockerfile:5-10 builds frontend, :27 copies dist into backend image, :37 CMD uvicorn app.main:app. The FastAPI backend (backend/app) serves API + console, so it is the deployed part.

- I1: no -> no (same). gitleaks: 1 hit backend/docs/backend_architecture.md:125 generic-api-key = prose false positive. backend/.env.example:18,20 seed passwords empty; seed_users (backend/app/auth/service.py:120-136) reads passwords from env only. README.md:193 mentions a passwordless demo login but publishes no email/password (that is an I3 matter, not a credential). No real credential found.
- I13: yes -> no (changed). Old sites: backend/app/localise/area.py:101-102 'except MagmaError: provinces = []' is optional enrichment: the volcano list is still returned in full (area.py:104-107), only province grouping is lost; frontend/src/pages/Area.tsx:84-91 still shows every volcano (non-matching ones in the 'outside' list), so no empty/fake data. backend/app/hazards/volcano.py:147-152 labels={} sets flags['level_label_missing']=True (recorded, visible flag). backend/app/magma/token_store.py:219-222 _message() returns '' only for the error text; the login failure is still recorded and raised (token_store.py:204-215). frontend/src/api/client.ts:54 res.json().catch(()=>null) then throws ApiError on !ok (client.ts:55-58), not a hidden failure. Other except sites (verification.py:24, earthquake.py:41, ground_movement.py:51, jobs.py:467, volcano.py:243, localise/service.py:49) are value-parse helpers returning None, not swallowed upstream failures.
- P1: no -> no (same). Only a failed-login limiter (backend/app/auth/service.py:61-91, login-only) and a receipt-page limiter (backend/app/main.py:70, backend/app/public/routes.py, /r/{code} only). No limiter on general /api routers (main.py:102-108). backend/app/magma/ratelimit.py is outbound.
- P2: yes -> yes (same). backend/app/security_headers.py:9-29 middleware (nosniff, X-Frame-Options DENY, Referrer-Policy, HSTS) installed at backend/app/main.py:99 in the deployed app; CSRF guard require_xrw backend/app/auth/deps.py:19-28 applied to routers at main.py:102-108.
- P4: yes -> yes (same). Logging configured backend/app/main.py:40-42 (logging.basicConfig, logger 'app'), used e.g. main.py:80-82, auth/service.py:128,135; central exception handlers backend/app/api/errors.py:13-43 mapping domain/MAGMA errors to consistent {'detail':...} JSON responses, installed at main.py:98.
