### BLU-MABENTI (folder 50_KuugaDrive__morethanwords)
Type: zip (GitHub snapshot)   Parts: FE (React/Vite/Leaflet, nginx) + BE (FastAPI, Valkey, scikit-learn) + scripts   Stack: python, node   Commit: drive/zip (morethanwords-7ecf36e)
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I13,I19 | P3,P7 | 4 | I8: osv backend/requirements.txt anyio 4.9.0 GHSA-82r6-8w77-94w6 CRITICAL, certifi 2026.7.22 GHSA-6q48-6c7w-9gw2 CRITICAL (transitive). I13: backend/app/magma_client.py:827 `except RedisError: pass` (also 139,177,214,750,915,...), backend/app/main.py:299 `except Exception:` MAGMA failure dropped without log, frontend/src/App.jsx:403 empty catch. I19: backend/requirements.txt only `>=`, frontend has no package-lock.json. P3: main.py:157-188,323-347 Query bounds/pattern/max_length. P7: main.py:93 /health with Valkey ping. |

M = 3, P = 2 -> 5 + 2 - 3 = 4.

Not counted (checked): I1 gitleaks 0; I2 env.example present; I3/I4 no admin/upload routes (GET-only API); I5 query params bounded; I6 https; I7 frontend calls own /api only, public WMS without credentials; I9 README has pip-audit/npm audit section; I10 semgrep 0, CORS explicit origins without credentials; I11/I12 all httpx calls have timeouts and mapped errors; I14 payload shape checks; I15 service modules separated; I16 magma_client.py logic below 800 after its embedded mock table, JSX file under 25%; I17 no junk; I18 base URLs configurable; I20 entry points resolve.
Missing practices: P1 no inbound rate limit, P2 no security headers in nginx.conf or app, P4 no logging and no global handler, P5 no tests, P6 no CI.

Flags: MOCK-DATA (USE_MOCK_DATA defaults to true in env.example:7 and config.py:14; invented earthquake records with fabricated magma.esdm.go.id "simulasi-*" links at magma_client.py:262-628; mode=mock is only in API meta, the frontend does not show it), NO-HISTORY (zip)
UNLISTED: Dockerfile:25 `uvicorn --reload` with a bind-mounted source in docker-compose.yml (dev mode in deploy config); main.py:458 report_id path param unconstrained and put into the MAGMA URL; no server-side logging at all.
Strength: Clean MAGMA client: token cache plus login cooldown, timeouts, 401/429 handling, shape checks, HTML sanitising, and bounded query params.
Weakness: Errors are silently swallowed with no logging, there are no tests/CI/lockfiles, and the transitive runtime deps include critical CVEs.
Confidence: high   Not verified: Dokumentasi PDF not read (I9 settled by README); git history (zip); whether the deployed instance runs in mock mode.
