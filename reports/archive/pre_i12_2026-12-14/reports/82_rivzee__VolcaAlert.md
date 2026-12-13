### Tektok (folder 82_rivzee__VolcaAlert)
Type: git   Parts: FastAPI backend + static frontend (single Vercel app)   Stack: Python (FastAPI, httpx, Pillow), vanilla JS/Leaflet   Commit: 3dd751b 2026-12-13 23:41:45 +0700
Aspect: Kualitas implementasi teknis (row 82, live row 81)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I8,I14,I16,I18 | P2,P7 | 2 | I1 app/static/index.html:698 operator admin token prefilled in client, same as server fallback app/main.py:48; I8 osv anyio 4.9.0 GHSA-82r6-8w77-94w6 CRITICAL, certifi GHSA-6q48-6c7w-9gw2 CRITICAL (transitive runtime); I14 app/magma_client.py:180 raw.get('data', raw) unchecked, then app/mitigation_engine.py:67,69 direct keys; I16 scripts/build_figcraft.py ~1587 code lines (Python 3020 total); I18 scripts/build_figcraft.py:8-9 absolute local Windows paths; P2 app/main.py:52-58 security headers middleware (vercel.json -> app/main.py); P7 app/main.py:69 /api/health |

Flags: CRITICAL-SECURITY (operator token in client), PROPRIETARY (Esri World Imagery, index.html:741), MOCK-DATA (review: directory/history levels from hard-coded catalog, not labelled as simulation, even in live mode)
Strength: Clean module split (MAGMA client with token reuse/cache, engine, poster, notifiers), timeouts on every outbound call, security headers, health endpoint, pip-audit doc.
Weakness: Admin token published in client, no tests/CI/logging/central handler, live MAGMA shape unchecked, critical transitive vulns, 1.6k-line build script with local paths.
Confidence: medium   Not verified: deployed MAGMA_MODE and whether Vercel overrides OPERATOR_ADMIN_TOKEN; real MAGMA response shape; I16 borderline (dev design-tooling script).
UNLISTED: in-memory broadcast history on serverless; /feed.xml 68 lookups per request; share link hard-codes volcaalert.id; semgrep useless-inner-function poster_generator.py:60.
