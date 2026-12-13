### tunggu deadline aja (folder 80_ZakiLearn__lorek)
Type: git (shallow)   Parts: BE (FastAPI, api/) + FE (React/Vite, frontend/) + offline scripts   Stack: Python 3.12 / TypeScript   Commit: 228547e 2026-12-13 23:40:51 +0700
Aspect: Implementasi (row 80, live row 79)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16,I19 | P2,P3,P5,P6,P7 | 8 | I16: frontend/src/pages/AdminPanelPage.tsx 1466 scc code lines = 32.6% of 4492 TS lines. I19: requirements.txt:1-8 only >=,< ranges, no Python lockfile for the deployed backend (vercel.json:6). P2: api/index.py:23-28 nosniff + X-Frame-Options middleware (deployed via vercel.json). P3: api/models/schemas.py:136-161, analysis.py:20-23. P5: tests/test_api_day1.py + test_api_day2.py, 13 cases / 66 asserts on own code. P6: .github/workflows/ci.yml:45 pytest. P7: api/routers/health.py:12 |

Not counted: P1 (rate limit only on login, api/index.py:31-36), P4 (loggers exist but no central exception handler).
Flags: NO-HISTORY
UNLISTED: config.py:18 JWT_SECRET falls back to a dev default if env unset; auth.py:31-36 login limiter trusts first X-Forwarded-For value; admin JWT in localStorage.
Strength: Clean layering (adapter/service/router), MAGMA token reuse in DB, timeouts, stale-cache fallback with log, Pydantic bounds, real tests + CI with pip-audit/gitleaks.   Weakness: 1.5k-line admin page component; unpinned Python dependencies.
Confidence: high   Not verified: history (shallow clone); runtime behaviour of the live deploy; Python transitive vulns (osv cannot resolve ranges).
