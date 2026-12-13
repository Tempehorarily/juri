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
