### PlsJuara (folder 70_EkinIOT__VULKARA)
Type: git   Parts: backend (FastAPI) + web (static HTML/JS served by backend)   Stack: Python/FastAPI/SQLAlchemy, vanilla JS   Commit: 7a31cf4 2026-12-10 20:08:50 +0700
Aspect: Implementasi (row 70, live row 69)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I6 | P2,P3,P5 | 7 | I6: APP_URL `http://brianmacrio.pythonanywhere.com/`. P2: backend/app/main.py:30-44 (CSP, nosniff, XFO, Referrer-Policy, Origin check), registered main.py:87. P3: backend/app/schemas.py:6-24 used at api/auth.py:19, api/petugas.py:102,113. P5: backend/tests/test_api.py + test_ingest_audit.py, 25 cases, ~80 asserts against create_app/TestClient. |

Not counted: P1 (limit only on login, api/auth.py:27-34), P4 (no global exception handler), P6 (no CI), P7 (no health route). No deploy config in repo, so P2 is judged on the only runnable part (README `uvicorn app.main:app_factory --factory`).

I8 note: osv reports CRITICAL anyio 4.9.0 and certifi 2026.7.22 only from its own resolution of the unpinned ranges in backend/requirements.txt. The runtime lockfile backend/requirements.lock.txt:3,6 pins anyio 4.16.0 and certifi 2026.11.20 (both past the fix), and osv found nothing in that file. Recorded as no; the juror may want to confirm this reading.
I12/I14 N/A: there is no outbound HTTP call. LiveMagmaClient is a stub that always raises (magma_client.py:112-117), and the app runs only on a labelled SIMULASI fixture.

Flags: none
Unlisted: MAGMA live client not implemented (relevant to the API aspect); login limiter is in memory per process (acknowledged in README).
Strength: clean layering (routes -> services/ingest/audit), strict pydantic input, security headers + Origin CSRF check, argon2 PINs with hashed session tokens, real API tests.
Weakness: demo URL is plain http; no CI, no health endpoint, no central error handler; the MAGMA client is a stub.
Confidence: medium (I8 depends on reading the lockfile over the osv range resolution)   Not verified: live deployment config on PythonAnywhere (not in repo); history (shallow clone).


## I12 strict re-audit (14 Dec 2026)
I12 changed N/A -> no: No outbound external HTTP call exists: LiveMagmaClient.fetch only raises MagmaNotConfigured (backend/app/magma_client.py:112-117); MockMagmaClient reads a fixture; no requests/httpx/urllib import in backend/app. Browser web/js/api.js:21 fetch is same-origin to the team's own backend.
**Nilai Implementasi: 7 -> 7.**
