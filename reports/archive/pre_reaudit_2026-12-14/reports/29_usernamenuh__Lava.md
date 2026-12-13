### Do'a Ibu Luar Biasa (folder 29_usernamenuh__Lava)
Type: git   Parts: backend (Python FastAPI) + frontend (React/TS, Vite, nginx)   Stack: FastAPI, SQLAlchemy, PostgreSQL, Evolution API (WhatsApp), React 19   Commit: 8ba55cd 2026-12-13 22:28:10 +0700
Aspect: Implementasi (row 29, live row 28)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I13,I19 | P2,P3,P5,P7 | 6 (5 + 4 - 3) | I8: osv on backend/requirements.txt: pyjwt 2.8.0 GHSA-ffc3-869f-jxw9 CRITICAL, python-multipart 0.0.9 HIGH, anyio/pillow/certifi CRITICAL. I13: backend/services/whatsapp_location.py:172 `except Exception: pass` around a MAGMA get_volcano_var_data call; evolution_client.py:100 and magma_auth.py:159 also discard errors silently. I19: backend/requirements.txt:1-24 has only `>=` ranges and the backend has no lockfile. P2: main.py:79-99 SecurityHeadersMiddleware and frontend/nginx.conf:22-26 (CSP and others). P3: Pydantic models with bounds, admin.py:60-80 and whatsapp.py:20-58, used by the handlers. P5: 102 backend pytest cases with about 740 asserts, plus 13 vitest cases with 39 expects. P7: main.py:109 /health. |

Not counted (no): I1 (gitleaks hits are placeholders or test fixtures), I3/I4 (the admin router needs auth at admin.py:58), I9 (README.md:306-308 has pip-audit and npm audit results), I12 (every outbound call has a timeout), I16 (agent_router.py is about 14% of backend Python). P1: rate limiting covers login only (auth.py:33). P4: logging is present but there is no central exception handler. P6: there is no CI.

Flags: PROPRIETARY (Groq, Gemini and OpenRouter AI APIs; Google Translate gtx endpoint; Edge TTS)
UNLISTED: hand-rolled XOR/SHA-256 keystream encryption of stored API keys (ai_config_service.py:80-125); the Evolution API container has CORS `*` with credentials (docker-compose.yml:117-119, bound to localhost); fixed-IP extra_hosts for the MAGMA host (docker-compose.yml:47); an unofficial Google Translate endpoint (regional_language.py:488); the whole upload is read into memory before the size check (admin.py:597); print is used instead of logger (geo_location.py:454); the README says 0 pip-audit vulnerabilities, but the backend requirements are unpinned and osv disagrees.
Strength: clean service layer, solid MAGMA client (timeouts, retries, failure cache, shape checks), strong auth and input validation, and a large real test suite.
Weakness: backend dependencies are unpinned, so osv resolves vulnerable floor versions; some error paths are silently swallowed; no CI, no central error handler, and no general API rate limit.
Confidence: high   Not verified: git history (shallow clone); which versions the deployed container actually resolves; the runtime behaviour of the deployed app.
