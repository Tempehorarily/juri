### WASKITA (folder 91_dapa20__waskita-magma-hack-2026)
Type: git   Parts: BE (FastAPI, Vercel serverless via api/index.py) + FE (React/Vite)   Stack: Python, React   Commit: eb5624f 2026-12-13 19:53:29 +0700
Aspect: Implementasi (row 91, live_row 90)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8 | P1,P2,P3,P5,P7 | 9 | I8: osv on requirements.txt (Vercel runtime) and backend/requirements.txt, transitive anyio 4.9.0 GHSA-82r6-8w77-94w6 CRITICAL, certifi 2026.7.22 GHSA-6q48-6c7w-9gw2 CRITICAL. P1: backend/app/security.py:66-115 RateLimitMiddleware on all /api, applied main.py:84. P2: security.py:28-56 headers, applied main.py:83 (deploy: vercel.json -> api/index.py imports app.main). P3: main.py:234,279-281,442-446,510 Query bounds + security.py:145-155. P5: backend/tests 8 files, 49 cases, ~115 asserts on own code. P7: main.py:162 /api/health |

Flags: PROPRIETARY (frontend/src/pages/Dampak.jsx:8,109-111 Google Earth Engine iframe; README claims no proprietary services)
Strength: clean layering (magma client with timeout/retry/429/token cache, ingest, parse, analysis), bounded query validation, headers + rate limit wired in the deployed app, real tests.
Weakness: critical transitive Python vulns (anyio, certifi) despite docs claiming 0 audit findings; no central error handler/logging (P4), no CI.
Confidence: high   Not verified: whether the in-memory rate limiter is effective on Vercel serverless (per-instance); osv transitive resolution not cross-checked against an actual lockfile (Python has no lockfile).

Unlisted: docs/security/SUMMARY.md clean-scan claim contradicted by osv (covered by I8); MapView.jsx:173 silent catch on optional GeoJSON overlay (best-effort, not I13); CORS allowlist lists only localhost.
