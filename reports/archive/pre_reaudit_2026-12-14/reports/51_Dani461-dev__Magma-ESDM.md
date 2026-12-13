### PNL After Sidang (folder 51_Dani461-dev__Magma-ESDM)
Type: git   Parts: backend (FastAPI, deployed) + frontend (React/Vite + Capacitor) + lensa/gunungapi/gerakantanah (data modules + second FastAPI service)   Stack: Python 3.12, FastAPI, httpx, SQLite; React 19, TypeScript   Commit: 81c23a2 2026-12-13 22:44:38 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I11,I13,I18,I19 | P1,P2,P3,P4,P5,P6,P7 | 5 (5 + 5 - 5) | see below |

Mistakes:
- I8: osv: backend/requirements.txt anyio 4.9.0 (GHSA-82r6-8w77-94w6, CRITICAL) and h11 0.9.0 (GHSA-vqfr-h8mv-ghfj, CRITICAL), both transitive runtime; requirements.txt certifi 2026.7.22 (CRITICAL). The `tar` hit is dev-only and excluded.
- I11: lensa/feed_cap.py:161 makes an httpx.post to ntfy with no try/except, and the `pantau` loop at lensa/feed_cap.py:204-206 has no error handling. One network failure stops the watcher.
- I13: backend/app/services/lembar.py:194-195 (`except Exception: reports = {}`), terdekat.py:36-37, geokode.py:47-48, foto.py:67-68 (`except GatewayError: return []`) and deteksi.py:40-41 all drop the error without logging it. lensa/app/main.py:78-81 has a catch-all 500 handler that does not log.
- I18: lensa/gateway.py:23 hard-codes the MAGMA base URL with no env override. gunungapi/pull_var.py, gerakantanah/lokasi.py and lensa/feed_cap.py use it. scripts/fetch_samples.py:20 does the same.
- I19: backend/requirements.txt (the deployed part, Dockerfile.railway) has only `>=` ranges and there is no Python lockfile.

Practices:
- P1: lensa/app/main.py:35-54 has a per-IP rate limit on all `/api/` and `/feed/` routes. This is in the lensa service only; the deployed backend limits only login.
- P2: backend/app/main.py:72-79 sets security headers on every response.
- P3: request handlers use pydantic models with bounds (ikuti.py:24-28, lembar.py:19-25, admin.py:105-107).
- P4: backend/app/main.py:82-94 has a central GatewayError handler, and the code uses the logging module (scheduler.py:63, push.py:80, impor_snapshot.py:160).
- P5: 238 test cases with 639 assertions on the team's own code (backend/tests, tests/).
- P6: .github/workflows/ci.yml and tests.yml run pytest.
- P7: /api/health (routers/health.py:12) is wired into the railway.json healthcheck.

Not mistakes: I3 (admin routes use Depends auth, admin.py:55-74), I4 N/A (no upload), I5, I7 (frontend calls only its own API), I9 (docs/AUDIT_DEPENDENSI.md), I10 (the semgrep SQL hits are bound-placeholder false positives), I12, I14, I15, I16, I17, I20. I6 is UNVERIFIABLE: the sheet URL has no scheme.

Flags: none
UNLISTED: public GET /api/kesesuaian forces ttl=0 MAGMA fetches on every call (quota drain risk). cap_parser.py uses stdlib xml.etree although defusedxml is in requirements. The deployed backend has no general rate limit. frontend package.json uses `latest` (the lockfile pins versions). /api/health exposes base URL and token-status details.
Strength: The MAGMA gateway is careful: one reused token, throttle, endpoint allowlist, timeouts, cache fallback. Input is validated with pydantic. There is a large real test suite with CI.   Weakness: Errors are silently dropped in several service paths. The data/CLI modules are weaker (hard-coded MAGMA URL, an unguarded ntfy call). Backend dependencies are unpinned and pull in vulnerable transitive packages.
Confidence: medium   Not verified: the live app URL scheme. Whether the lensa service and feed_cap watcher are actually deployed: I11, I18 and P1 all rest on lensa/ code, not the Railway backend, and the juror may want to review those. Git history (shallow clone).
