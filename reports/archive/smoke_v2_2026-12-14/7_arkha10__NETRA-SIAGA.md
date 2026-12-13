### 你承諾的免費資料在哪裡 (folder 7_arkha10__NETRA-SIAGA)
Type: git   Parts: backend (services/api, FastAPI) + mobile (apps/mobile, Flutter) + shared contracts + infra   Stack: Python/FastAPI/SQLAlchemy, Flutter/Dart (Riverpod, Dio), Docker Compose + Caddy   Commit: 23bb0bc 2026-12-13 15:54:08 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I17 | P2,P3,P4,P5,P7 | 9 (5 + 5 - 1) | I17: release/app-release.apk (53 MB built APK). P2: middleware.py:249-255 security headers, applied main.py:80. P3: schemas/auth.py:10-24 pydantic bounds used by auth.py:48,91; magma.py:41-42,52,58 Query bounds. P4: logging.py:45-62 JSON logger + errors.py:39-70 global handlers (main.py:88). P5: backend 12 cases/100 asserts, mobile 24 cases/63 expects on own code. P7: main.py:90 /health/live, main.py:99 /health/ready. |

Not mistakes (checked): I1 gitleaks 0, placeholders only; I2 .env.example; I3 coordinator routes need auth + verified coordinator role (deps.py:53-64); I4 N/A no uploads; I5 pydantic validation; I6 UNVERIFIABLE (APP_URL cell says "Juri Konten"); I7 mobile talks only to own backend; I8 osv 0 results (uv.lock, pubspec.lock); I9 docs/pip_audit_report.md; I10 semgrep only useless-inner-function false positives; I11-I14 MAGMA client has 15 s timeouts, error mapping for 401/429/5xx, stale-cache fallback, isinstance shape checks (client.py:305-346, 398-414; token_provider.py:109-147); I15 services layer present; I16 sos.py 963 lines is about 16% of Python (under 25%); I18 env-overridable settings; I19 lockfiles; I20 referenced files exist. Not counted: P1 (config.py:50 app_rate_limit_per_minute is never used), P6 (no CI).

Flags: UNLISTED
- Backend ORM package `services/api/app/models/` is missing from the repo (.gitignore:35 `models/` ignores it). main.py:21, deps.py:12, every router, seed.py, alembic/env.py:12 and the backend tests import it, so the backend as submitted cannot start or run its tests. Scored as UNLISTED (literal I20 not met: the referenced files exist). **The juror should decide whether this counts as I20.** If it does, the score is 8.
- Demo account password hard-coded in the mobile client (apps/mobile/lib/core/api/http_api_client.dart:162, value redacted). Every install auto-logs into a shared demo account.
- Tokens are stored in SharedPreferences (acknowledged as a follow-up). The dependency scan covers the backend only.

Strength: The MAGMA adapter is careful and backend-only: token single-flight with the 1-login/hour guard, rate budget, endpoint allowlist, cache with stale fallback, timeouts, and HTML sanitising. It also has security headers, structured logging with redaction, health checks and real tests on both parts.
Weakness: The gitignore rule leaves out the whole `app/models` package, so the backend cannot be rebuilt from source. A 53 MB release APK is committed, and there is no CI.
Confidence: medium (the score depends on the juror's reading of the missing models package)   Not verified: runtime behaviour (static only), mobile dependency vulnerabilities beyond osv, history (shallow clone), demo URL (no URL given).


**Juror ruling (14 Dec 2026):** missing `app/models` package counts as I20; hard-coded demo-account password in the mobile client counts as I1 (flag CRITICAL-SECURITY). Mistakes I1,I17,I20; practices P2,P3,P4,P5,P7. **Final score: 7** (was 9).
