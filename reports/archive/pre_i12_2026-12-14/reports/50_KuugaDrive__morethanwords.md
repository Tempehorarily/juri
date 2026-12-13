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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 4 -> 4.** Mistakes now: I8,I13,I19. Practices now: P3,P7. Flags: MOCK-DATA,NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: docker-compose.yml runs backend (FastAPI, backend/Dockerfile uvicorn app.main:app) + frontend (nginx serving Vite build, frontend/nginx.conf proxies /api/ to backend:8000) + valkey. Both backend and frontend nginx are the live parts. No railway/vercel/render config.

- I1: no -> no (same). gitleaks.json = [] (0 hits); env.example:3-4 placeholders (MAGMA_SECRET_KEY=isi_...); backend/app/config.py:6-7 empty defaults; README has no demo login (only describes MAGMA_APP_ID/SECRET_KEY env vars)
- I13: yes -> yes (same). Catch: backend/app/main.py:299 'except Exception:' around magma_client.fetch_earthquakes in GET /api/v1/bogor/deep-dive (main.py:243): no log, no error field; earthquake_records stays [] and meta is replaced by a generic source/disclaimer block. Reaches client: main.py:310-318 returns 200 with run_bogor_zone_clustering([]) whose model block reports backend/app/bogor_analysis.py:759 'magma_earthquakes_integrated': 0 and :760 'seismic_feature_active': false, i.e. a MAGMA failure is presented to the API client as 'zero earthquakes integrated'. (The web UI separately shows an error from the parallel /clusters call, App.jsx:315-322, but the deep-dive API response itself hides the failure.) Not I13: magma_client.py:139, 750, 827 (and similar RedisError: pass) are best-effort Valkey cache/cooldown work; clustering.py:164 sets one algorithm's comparison metrics to null (visible null, side metric); App.jsx:270 optional ground-movement detail set to null; App.jsx:403 keeps previous exposure, and the panel displays exposure.analysis_radius_km of the kept result (LocationDetailPanel.jsx:419,427), so not shown as new data.
- P1: no -> no (same). backend/app/main.py: only CORSMiddleware (main.py:28-34), no slowapi/limiter; frontend/nginx.conf:1-47 has no limit_req. Only outbound MAGMA login cooldown (magma_client.py), which does not count.
- P2: no -> no (same). frontend/nginx.conf add_header only Cache-Control (assets and / locations); no security header middleware in backend/app/main.py; CORS is not a security header.
- P4: no -> no (same). No logging/logger/print in backend/app/*.py (grep empty); no app.exception_handler or error middleware in main.py; errors handled per route with HTTPException.


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. morethanwords-7ecf36ef0ca5b0099343153880968f1f7aedf153/backend/app/magma_client.py has 1105 code lines and Python is 30% of own code, so I16 = yes. **Nilai Implementasi: 4 -> 3.**
