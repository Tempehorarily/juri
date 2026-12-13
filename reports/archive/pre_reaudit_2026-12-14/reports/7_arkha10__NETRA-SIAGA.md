### 你承諾的免費資料在哪裡 (folder 7_arkha10__NETRA-SIAGA)
Type: git (shallow)   Parts: backend (services/api) + mobile (apps/mobile) + shared contracts + infra   Stack: Python FastAPI / SQLAlchemy / Valkey; Flutter (Riverpod, Dio)   Commit: 23bb0bc 2026-12-13 15:54:08 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I17,I20 | P2,P3,P4,P5,P7 | 7 (5 + 5 - 3) | I1: apps/mobile/lib/core/api/http_api_client.dart:162 hard-coded password for auto-provisioned shared demo account (redacted). I17: release/app-release.apk (53 MB built APK). I20: services/api/app/main.py:21 and api/deps.py:12 import `app.models`, but services/api/app/models/ is missing (ignored by .gitignore:35 `models/`), so Docker CMD / README `uvicorn app.main:app` cannot start. P2: core/middleware.py:235-243 security headers. P3: schemas/sos.py:27-50 pydantic bounds used by sos.py:116. P4: core/logging.py:45-59 + middleware.py:223 + core/errors.py:38-70 global handlers. P5: backend 12 cases/100 asserts, mobile 24 cases/63 expects. P7: main.py:90-114 /health/live, /health/ready. |

Not mistakes: I6 UNVERIFIABLE (APP_URL cell = "Juri Konten"); I4 N/A (no uploads). osv 0 vulns; pip-audit report in docs; timeouts and error mapping on all outbound calls (magma/client.py:314-346, token_provider.py:116-147); MAGMA server-side only.
Unlisted: JWTs in SharedPreferences; demoMode forced true; heavy DB logic in route handlers; backend tests cannot run (same missing models root cause); pip-audit covers backend only.

Flags: CRITICAL-SECURITY (client-side hard-coded demo account password), NO-HISTORY (shallow, 1 commit)
Strength: Well-layered FastAPI backend with careful MAGMA adapter (single-flight token, budgets, timeouts, endpoint allowlist), security headers, structured logging, central error handlers, health checks, and real tests on both parts.
Weakness: The ORM models package was excluded by an over-broad `.gitignore` rule, so the backend as submitted cannot start; a built APK and a hard-coded demo login ship in the repo.
Confidence: high   Not verified: whether the missing app/models exists on another branch (only main present); runtime behaviour (static review only); no CI to show tests ever ran.
