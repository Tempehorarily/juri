### Kang Rongsok (folder 19_Bagusseptian__Magnovac)
Type: git   Parts: backend (FastAPI) + frontend (React/Vite, Capacitor Android) + ESP32 firmware   Stack: python, node   Commit: 752dd55 2026-12-13 22:29:38 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I7,I8,I13,I16,I17,I19 | P1,P3,P5,P6,P7 | 4 | I7 frontend/src/components/OsmImpactRadarMap.tsx:414 (browser loads MAGMA public WMS); I8 osv backend/requirements.txt certifi GHSA-6q48-6c7w-9gw2 CRITICAL, anyio GHSA-82r6-8w77-94w6 CRITICAL (transitive runtime); I13 backend/app/sources/weather.py:201, sources/magma.py:254,262 `except Exception: pass`; I16 ObservatoryPages.tsx 4918 code lines (43% of TS), main.py 1958 (26% of Python); I17 frontend/public/magnovac.apk; I19 backend/requirements.txt only `>=` ranges, no lock. P1 main.py:827-858 login throttle (429); P3 models.py:297-336 pydantic bounds + Query bounds; P5 70 pytest cases / 311 asserts; P6 .github/workflows/ci.yml pytest+build+audit; P7 main.py:805 /api/health |

Flags: CRITICAL-SECURITY (I7: public MAGMA WMS endpoint called from the browser; no credentials exposed)
Strength: Careful MAGMA client: credentials server-only, token reused with a 1-hour login gate, timeouts on every call, stale-cache fallback, all admin routes authenticated, 70 real tests run in CI.
Weakness: Very large files (ObservatoryPages.tsx 5170 lines, main.py 2271), silent `except: pass` in data sources, built APK committed, unpinned Python dependencies with critical transitive CVEs.
Confidence: medium   Not verified: whether the osv-resolved Python versions match the deployed image; P1 is a login-only throttle (juror may decide it is too narrow; without it the score is 3); I7 counts a public, credential-free WMS tile layer.


**Ruling 14 Dec:** public MAGMA WMS tiles in the client are not I7 (CRITICAL-SECURITY flag for that removed). Mistakes I8,I13,I16,I17,I19; practices P1,P3,P5,P6,P7. **Score 5** (was 4).


**Ruling 14 Dec:** P1 needs a rate limit on the general API; this team limits only some endpoints. Practices P3,P5,P6,P7. **Score 4** (was 5).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 4 -> 4.** Mistakes now: I8,I13,I16,I17,I19. Practices now: P3,P5,P6,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Single Docker web service on Render: render.yaml:4-7 (runtime: docker, dockerfilePath: ./Dockerfile); Dockerfile builds frontend (stage 1) and serves it from the FastAPI backend (Dockerfile:24 CMD uvicorn app.main:app). Deployed part = backend/app (FastAPI) + built frontend. render.yaml:10-11 sets APP_ENV=production.

- I1: no -> no (same). gitleaks hits re-read: weather.py:101-102 variable names (false positive); tests/*.py fixtures; main.py:719 + config.py:36,38 dev default admin password/session secret (magn...), also printed in README.md:222 as a LOCAL login. Not a working live login: main.py:723-736 _guard_default_secrets raises RuntimeError when APP_ENV=production, and render.yaml:10-13 sets APP_ENV=production with ADMIN_PASSWORD sync:false. Frontend app code has no hard-coded login (only e2e specs frontend/src/tests/*.spec.ts, test code). No server secrets/private keys committed.
- I13: yes -> yes (same). frontend/src/App.tsx:223-224 loadEarthquakes `catch { // Abaikan }` (also non-ok response silently ignored at App.tsx:218-222) with no log, no error state; earthquakes stays [] (initial state) and frontend/src/components/ObservatoryPages.tsx:3002-3004 renders 'Tidak ada titik gempa cocok dengan filter saat ini' (no earthquakes) as if real. Old sites re-checked and NOT I13: weather.py:70 and magma_v2.py:634 cache-read failures fall through to a fresh fetch; weather.py:201 cache write (best-effort); magma.py:254,262 optional detail/VONA enrichment (best-effort); main.py:140,149 parse of admin-saved posts/shelters that were serialized from validated models (main.py:1080-1085, 1141-1146), practically unreachable fallback.
- P1: no -> no (same). Only a per-username login failure throttle main.py:827-858 (429 at main.py:854). No limiter on general API routes (no slowapi/middleware in backend/app). magma_v2.py:437 _respect_rate_limit is outbound MAGMA throttling, does not count.
- P2: no -> no (same). No security headers or CSRF in backend/app (grep for X-Frame/CSP/nosniff/HSTS/Referrer/csrf/middleware: none; only CORSMiddleware main.py:796-802). render.yaml has no headers. frontend/nginx.conf is used only by the local docker-compose, not by the Render deploy.
- P4: no -> no (same). Logging configured main.py:76-81 and used, but no central error handler: no @app.exception_handler, no error middleware in backend/app.
