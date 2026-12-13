### Do'a Ibu Luar Biasa (folder 29_usernamenuh__Lava)
Type: git   Parts: BE (Python/FastAPI) + FE (React/TypeScript/Vite, nginx)   Stack: python, node   Commit: 8ba55cd 2026-12-13 22:28:10 +0700
Aspect: Implementasi (row 29, live row 28)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I13,I19 | P2,P3,P5,P7 | 6 | I8: osv on backend/requirements.txt (runtime) pyjwt 2.8.0 GHSA-ffc3-869f-jxw9 CRITICAL, python-multipart 0.0.9 HIGH (floors of `>=` ranges, requirements.txt:6,18). I13: backend/services/evolution_client.py:100 `except Exception: pass` on an outbound call; backend/services/whatsapp_location.py:172 `except Exception: pass` around a MAGMA lookup. I19: backend/requirements.txt:1-24 has only `>=` ranges and no lockfile. P2: backend/main.py:79-99 security headers middleware plus frontend/nginx.conf:22-26 CSP. P3: pydantic models with bounds in admin.py:60-129, whatsapp.py:22-36, auth.py:65-73. P5: backend/tests has 102 cases and about 740 asserts against own modules. P7: backend/main.py:109 /health. |

M = 3, P = 4, score = 5 + 4 - 3 = 6.

Not counted: P1, because the only rate limit is on login (auth.py:33-49). P4, because logging is set up but there is no central exception handler. P6, because there is no CI folder. I16 is not counted: agent_router.py has about 2231 code lines, but that is only about 15% of the own Python code, below 25%.

Flags: PROPRIETARY (Groq/Gemini/OpenRouter LLM APIs, Google Translate endpoint, Edge TTS, WhatsApp via Evolution API; README lists Ollama as a local alternative for the LLM)

UNLISTED:
- The Evolution webhook is open when WEBHOOK_SECRET is empty, which is the default (webhook.py:211).
- docker-compose.yml has weak default fallbacks for the DB password and the Evolution key (lines 45, 70, 115, 171).
- The Evolution API container sets CORS `*` with credentials (compose:153-155).
- docker-compose.yml:83 pins the MAGMA host to a fixed IP.
- The login limiter and the webhook dedup cache are in memory only.
- SECURITY.md reports a clean scan, but osv finds vulnerabilities in the floor versions.

Strength: A clear service layer. Every outbound call has a timeout, and MAGMA responses get defensive shape checks. Pydantic validation is thorough, admin and upload routes require auth, and there is a large real test suite.
Weakness: The Python backend has no lockfile (only `>=` ranges, so osv reports high/critical issues at the floor versions). Some errors are silently swallowed. There is no central error handler, no CI, and no rate limit on the general API.
Confidence: medium. I8 depends on osv resolving the `>=` floors; the Docker build would install newer versions.
Not verified: The versions actually installed in the deployed image. Whether the tests pass (not run). The live app (no network used).
