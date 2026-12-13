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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 8 -> 9.** Mistakes now: I8. Practices now: P2,P3,P5,P6,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Azure VPS: backend/ (FastAPI via deploy/jangkau.service:26 ExecStart uvicorn app.main:app) behind Caddy, which also serves web/dashboard/dist (deploy/Caddyfile:13-23 /api/* -> 127.0.0.1:8000, :26-28 dashboard dist; installed by deploy/setup.sh:136). README.md:11,162 names this as the live demo. web/dashboard/vercel.json is a secondary/static host, not the live app; web/prototype is the separate Vercel simulation demo.

- I1: no -> no (same). reports/tool_output gitleaks.json = [] (0 hits); no demo login or password in README/docs (README.md:228 and docs/DEPLOY.md:148 only describe creating an operator via script with a prompted password); operator accounts from env OPERATOR_AKUN (backend/app/auth.py:54-61); MAGMA creds only in env templates with empty values
- I13: yes -> no (changed). Old sites re-checked: web/dashboard/src/features/jangkau/api/store.ts:104 health .catch(()=>null): main data /api/gunung (:112) is not swallowed and errors reach galat state (:181-182); with health null the freshness hook marks data stale (api/umur.ts:11-13 stale when no timestamp), so the failure is not hidden as fresh data. store.ts:108-109 replay status catch: only in replay mode with operator session, optional status. beranda/latar.ts:470 and beranda/index.tsx:37: decorative landing background (static village JSON / WebGL fallback, comment 'tanpa WebGL: latar polos'). lembar.tsx:87, lapangan/tiket.tsx:79: offline map cache warming (best-effort). details-layer.ts:115, medan-3d.tsx:310: 3D model preload (optional enrichment). components/ui/map.tsx:46: library preload, real load re-throws (:41-43). Backend catches log (sumber.py:115,154,167; adapter.py:253; sungai.py:65); adapter.py:66-94 are value-parse helpers.
- P1: no -> no (same). backend/app/api/umum.py:50-66 per-IP limiter batasi applied only to lembar.py:156,193, notifikasi.py:60,78, laporan.py:203; general read routes (gunung.py, zona.py, /api/kuota main.py:70, /api/health) have no limit; Caddyfile has no rate_limit
- P2: yes -> yes (same). backend/app/main.py:36-52 http middleware sets X-Content-Type-Options, Referrer-Policy, X-Frame-Options, Permissions-Policy, CSP on /api/*, HSTS on all backend responses (deployed part); deploy/Caddyfile:31-42 header block for static dashboard, installed by deploy/setup.sh:136
- P4: no -> no (same). logging used (main.py:10,66; scheduler.py; sumber.py) but no central error handler: grep finds no exception_handler/add_exception_handler in backend/app; only middleware is the header middleware main.py:36-52 (no try/except); framework default error responses only


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. web/dashboard/src/features/jangkau/lapangan/pendaki.tsx has 804 code lines and TypeScript is 72% of own code, so I16 = yes. **Nilai Implementasi: 9 -> 8.**
