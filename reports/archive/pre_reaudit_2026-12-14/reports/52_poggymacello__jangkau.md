### Tangkuban Tech (folder 52_poggymacello__jangkau)
Type: git   Parts: BE (FastAPI, Python) + FE (React/Vite/TS dashboard PWA) + static prototype + data build script   Stack: python, node   Commit: 669c939 2026-12-13 23:28:42 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I13 | P2,P3,P5,P6,P7 | 8 | I8: osv on backend/requirements.txt (runtime), transitive aiohttp 3.9.5 GHSA-63hf-3vf5-4wqf 9.1, anyio 4.9.0 9.3, certifi 2026.7.22 CRITICAL. I13: web/dashboard/src/features/jangkau/api/store.ts:104 and :107-109 `.catch(() => null)` on API calls, features/beranda/latar.ts:470 `.catch(() => {})` on the village data fetch. P2: backend/app/main.py:36-52 header middleware + deploy/Caddyfile:30-40. P3: pydantic models with bounds in api/laporan.py:44-62, operator.py:14-16, replay.py:29-32, plus Path patterns in umum.py:13-15. P5: backend/tests has 164 tests and 547 asserts. P6: .github/workflows/ci.yml:335-363 (ruff, pytest, pnpm lint). P7: main.py:58 /api/health |

Not counted: P1 (the limiter in umum.py:50-65 covers only the lembar, notifikasi and laporan routes, not gunung/zona) and P4 (logging is good, but there is no central exception handler).

Flags: none
Strength: A clean layered backend (gateway/adapter/engine/store). All MAGMA access goes through one client with timeout, cache, quota and 429 handling. Shape-safe adapters, strong input validation and auth on every operator action. Real test suite plus CI.
Weakness: The runtime transitive Python dependencies are not locked, so osv resolves vulnerable aiohttp/anyio/certifi. Some frontend data-store catches silently drop API errors.
Confidence: high   Not verified: the versions actually installed in production (the team says CI scans `pip freeze`, docs/KEAMANAN.md:80; I8 is based on the pinned osv resolution). Whether uvicorn trusts proxy headers for per-IP limits. Frontend has no tests. Live app not visited.
