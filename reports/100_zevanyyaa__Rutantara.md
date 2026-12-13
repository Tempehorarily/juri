### Katanya Jago (folder 100_zevanyyaa__Rutantara)
Type: git   Parts: backend (FastAPI) + static frontend served by backend   Stack: Python 3.11 FastAPI/SQLAlchemy, vanilla JS + Leaflet   Commit: a0744dc 2026-12-14 00:12:28 +0700
Aspect: Implementasi (row 100, live row 99)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I5,I9,I10,I18,I19 | P2,P3,P4,P5,P6,P7 | 5 + 5 - 5 = **5** | see below |

Mistakes:
- I5: `backend/app/schemas/laporan.py:13-16,36-40`: lat/lon/deskripsi/pesan/status have no bounds or length limits. lat/lon feed the query at `api/v1/user/lapor.py:44-46`.
- I9: no dependency scan result in README/docs. There is only a CI job (`.github/workflows/security-scan.yml`, pip-audit with `|| true`).
- I10: semgrep ERROR insecure-innerhtml at `frontend/admin/js/pengguna.js:15`. Line 18 puts the user-registered `u.nama` (`schemas/auth.py:11`) into innerHTML without escaping, which allows stored HTML injection into the admin page. The CSP `script-src 'self'` (`core/middleware.py:56-63`) limits script execution. The semgrep SQL hits in `magma_store.py:115-116` are false positives (parameterized).
- I18: `backend/run_server.ps1:3` uses `Set-Location` to an absolute local Windows user path (redacted). It cannot be overridden.
- I19: `backend/requirements/base.txt` and `pyproject.toml` use only `>=` ranges, with no lockfile.

Practices:
- P2: `main.py:101` → `core/middleware.py:45-72` sets CSP, XFO, nosniff and HSTS.
- P3: pydantic schemas with bounds, used by routes: `schemas/auth.py:8-12`, `public/geohazard.py:83-89`, Query bounds in `user/status.py:52-54`.
- P4: `main.py:119` → `core/exceptions.py:64-82` gives consistent JSON errors and logs them. structlog access/error logging is in `core/middleware.py:25-41`.
- P5: 178 test cases and 353 asserts on own code (e.g. `tests/unit/test_dedup.py`, `tests/geohazard/test_gateway.py`).
- P6: `.github/workflows/ci.yml` runs ruff and pytest.
- P7: `api/v1/public/health.py:16` (`/api/v1/health`, checks DB and cache).
- Not P1: slowapi `default_limits` has no effect because SlowAPIMiddleware is never added (`main.py:107-117`). Limits exist only on auth, one user route and the `/geohazard` token bucket. `/gempa`, `/user`, `/admin` and `/integrasi` have no limit.
- Live part: no deploy config file. The README production section runs `uvicorn app.main:app` via PM2, and the backend serves `/app/...`, which matches APP_URL.

Flags: none
UNLISTED: the browser `api.js:191` fetch has no timeout. The README lists seed demo logins marked local-only. Admin page loaders swallow errors silently (blank list). `main.py:116` has a bare `except: pass`. pip-audit uses `|| true`.
Strength: clean layering (api/services/repositories/domain); the MAGMA gateway is careful (server-side token, timeouts, stale-on-error cache with explicit state); a large real test suite; CI.
Weakness: no dependency lock and no documented scan; the general API has no rate limit; there are unescaped innerHTML sinks in the admin UI.
Confidence: medium.
Not verified: osv could not resolve packages (no lockfile), so I8 is UNVERIFIABLE. P1 is a judgement call (limits are partial: auth, geohazard, one user route). I5 and I10 are borderline: CSP mitigates I10, and most routes are validated except the report/check-in schemas.
