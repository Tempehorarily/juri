### WASKITA (folder 91_dapa20__waskita-magma-hack-2026)
Type: git   Parts: BE (FastAPI, Vercel serverless via api/index.py) + FE (React/Vite)   Stack: Python, React   Commit: eb5624f 2026-12-13 19:53:29 +0700
Aspect: Implementasi (double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I18 | P1,P2,P3,P5,P7 | 8 | I8: osv anyio 4.9.0 GHSA-82r6-8w77-94w6 and certifi 2026.7.22 GHSA-6q48-6c7w-9gw2 (CRITICAL, transitive, runtime requirements.txt + backend/requirements.txt). I18: backend/app/ingest/geo.py:23 MAGMA URL hard-coded, ignores settings.magma_base_url. P1: security.py:66-115 + main.py:84 (live part: vercel.json -> api/index.py:10). P2: security.py:28-56 + main.py:83. P3: main.py:200,234,279-281,442-446,510 Query bounds. P5: backend/tests 49 cases / ~115 asserts. P7: main.py:162 /api/health. |

M = 2, P = 5 -> 5 + 5 - 2 = 8.

Flags: PROPRIETARY (Google Earth Engine iframe frontend/src/pages/Dampak.jsx:8,111, documented in docs/components.md:81-89; Google Fonts frontend/index.html:12; README claims no proprietary services).
UNLISTED: MapView.jsx:165-173 silent failure for GeoJSON overlay layers (incl. KRB zones), judged optional overlay, not I13; rate limiter trusts X-Forwarded-For and is in-memory per serverless instance; SUMMARY.md claims 0 vulnerabilities while osv disagrees.
Strength: Clean layering (magma client / ingest / analysis / routes), well-behaved MAGMA client (token reuse, cooldown, throttle, 429/5xx handling, timeouts), security middleware and real tests.
Weakness: No central error handler or logging, no CI, transitive critical CVEs in runtime deps, one ingest script hard-codes the MAGMA host.
Confidence: medium (I18 borderline: single ingest script; P1/P2 effective on Vercel only for /api responses)
Not verified: live Vercel behaviour; whether headers reach the static frontend (served by Vercel CDN, not FastAPI); osv transitive resolution vs. actual installed versions.
