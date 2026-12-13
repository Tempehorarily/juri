### innamal a'malu binniyati (folder 62_RusdiansyahAlief19__pulih-hackathon)
Type: git   Parts: fullstack (FastAPI server + Jinja2/static JS + worker)   Stack: Python 3.12, FastAPI, SQLAlchemy, httpx, Leaflet   Commit: c8655ad 2026-12-13 19:58:27 +0700
Aspect: Implementasi (row 62, live row 61)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I13,I14 | P2,P3,P5,P6,P7 | 7 (5 + 5 - 3) | I8: osv requirements.txt anyio 4.9.0 GHSA-82r6-8w77-94w6 CRITICAL, certifi 2026.7.22 GHSA-6q48-6c7w-9gw2 CRITICAL (transitive runtime). I13: app/pasca.py:89-92 `except MagmaError: letusan = None` with no log -> warga.html:47 "Belum ada laporan letusan (VEN)"; pasca.py:93-96 -> warga.html:63. I14: app/magma/client.py:176-177 `data["token"]`, :224, :232-233 `int(g["ga_status"])` direct indexing, KeyError escapes MagmaError handlers. P2: app/main.py:18-24,60-67 security headers middleware + CSRF app/keamanan.py:39-49. P3: Form bounds admin_setup.py:185 (ge/le), :90-94,266 max_length. P5: 7 test files, 80 cases, 239 asserts. P6: .github/workflows/ci.yml ruff + pytest. P7: publik.py:216 /sehat, render.yaml healthCheckPath |

Deploy config: deploy/pulih-prod.service (podman compose: docker-compose.yml + prod + quick tunnel, Dockerfile CMD uvicorn app.main:app).
Not counted: P1 (only a login-attempt limiter, app/keamanan.py:27-36); P4 (logging configured app/main.py:50, but no central exception handler).

Flags: PROPRIETARY (Esri ArcGIS World Imagery tiles, app/static/pusat-kendali.js:29-31; OSM alternative at :34)
UNLISTED: docs/pip-audit.txt says clean while osv disagrees (covered by I8); transitive deps not locked; `except Exception` name fallback admin_aktivasi.py:99,181.
Strength: careful server-only MAGMA client (token reuse, encrypted token, login throttle, cache with stale label, timeouts everywhere), CSRF + headers, 80 real tests with CI and security workflow.
Weakness: some MAGMA fetch failures are shown to users as "no report" (pasca.py), required response fields indexed without shape checks, critical transitive CVEs.
Confidence: medium (I14 borderline)   Not verified: runtime behaviour, live deploy config actually used (inferred from deploy/pulih-prod.service + trycloudflare URL), git history (shallow).
