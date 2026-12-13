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
