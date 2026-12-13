### tinggal klik klik jadi (folder 61_Hamdi-Azzahid-Nasution__tinggal_klik_klik_jadi_MAGMA)
Type: git   Parts: backend (FastAPI) + frontend (React/Vite, nginx) + GIS script   Stack: python, node   Commit: 026edba 2026-12-13 21:48:58 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I6,I8,I9,I17,I19 | P3,P4,P5,P7 | 4 | I6: APP_URL http://203.194.115.224/; I8: osv anyio 4.9.0 GHSA-82r6-8w77-94w6 CRITICAL, h11 0.9.0 GHSA-vqfr-h8mv-ghfj CRITICAL (transitive, backend/requirements.txt); I9: no dependency scan in any README; I17: magma_after_body.txt / magma_after_headers.txt scratch dumps (.dockerignore:24-27 calls them scratch); I19: backend/requirements.txt:4-11 ranges, no Python lock. P3: backend/schemas/plume.py:102-150; P4: backend/main.py:32-34 + logger in services/magma/auth.py:286-323; P5: backend/tests 105 cases / 404 asserts; P7: backend/api/health.py:12, main.py:23 |

Flags: PROPRIETARY (CARTO basemap, frontend/frontend/src/lib/basemap.ts:8,29)
Strength: Clean layered backend (routers -> services -> schemas) with typed exceptions, timeouts, retries, token caching, shape checks and a large real test suite.
Weakness: Hygiene/deploy gaps: plain http demo, no dependency scan, critical transitive vulns, unlocked Python deps, no CI, no rate limit or security headers.
Confidence: medium   Not verified: I17 and I19 are borderline (scratch dump files; partial pins 3/10 exact) and worth a juror look; live deployment config on the VPS (deploy/backend.env) not in repo; osv versions resolved by the tool from ranges.
Unlisted: global exception handler does not log the exception (main.py:33); 97 MB data/raw/batas_kecamatan_jatim.geojson committed despite .gitignore (data, not junk).
