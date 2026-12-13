### Sigap-Posko (folder 14_NagataRafi__sigap-posko)
Type: git (shallow)   Parts: server (FastAPI) + app (Flutter web/Android/iOS)   Stack: Python 3.12 FastAPI + SQLAlchemy/PostGIS; Flutter/Dart (Riverpod, Dio)   Commit: 7baeb95 2026-12-13 14:12:30 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I7,I8,I16,I18 | P1,P3,P4,P5,P6,P7 | 6 (5 + 5 - 4) | I7 app/lib/core/config/app_config.dart:14-15 (client hits the WMS on the MAGMA host directly by default); I8 osv server/requirements.txt anyio GHSA-82r6-8w77-94w6 CRITICAL, certifi GHSA-6q48-6c7w-9gw2 CRITICAL (transitive); I16 validator_screen.dart 929 code lines, Dart ~67% of own code; I18 server/app/services/magma_client.py:403 MAGMA host URL hard-coded outside settings. P1 auth.py:87,150, points.py:449; P3 pydantic + Query bounds points.py:203-207; P4 core/errors.py:26-77 + logger in magma_client.py; P5 server 29 cases/~192 asserts, Flutter 38 cases/~162 expects; P6 server-ci.yml (ruff, pytest, pip-audit), app-ci.yml (analyze, test); P7 health.py:12 |

Flags: CRITICAL-SECURITY (I7: client calls the public MAGMA WMS directly, with no credentials), DISQUALIFY-REVIEW (magma_client.py:403-426 fakes a Chrome User-Agent and fetches WAF cookies from vsi.esdm.go.id/portalmbg before the MAGMA login; the committee decides whether this counts as evading protections), NO-HISTORY
Unlisted: token prefix and response body logged at INFO (magma_client.py:617-638); fixed demo password in server/scripts/seed.py:56; the rate-limit key trusts X-Forwarded-For (deps.py:349); SQL queries inside route handlers; stray test_tsunami.png; the dependency-audit summary in docs/SUBMISSION.md:113 is left as a TODO.
Strength: Clean layered FastAPI backend: role-guarded admin/validator routes, upload checks with re-encoding, MAGMA token cache/stale fallback with timeouts, real tests in both parts and CI that runs them.
Weakness: Transitive CRITICAL vulnerabilities in the runtime Python deps, oversized Flutter screen files, and MAGMA-host URLs hard-coded or called from the client.
Confidence: medium   Not verified: I7 and I18 are judgement calls on MAGMA-host URLs (public WMS with no credentials; WAF warmup URL). I16 line count is my own count of non-blank, non-comment lines, because scc.json has no per-file data. I9 counted as present on a thin "pass" statement. Nothing was run.


**Ruling 14 Dec:** public MAGMA WMS tiles in the client are not I7 (CRITICAL-SECURITY flag for that removed). Mistakes I8,I16,I18; practices P1,P3,P4,P5,P6,P7. **Score 7** (was 6).


**Ruling 14 Dec:** P1 needs a rate limit on the general API; this team limits only some endpoints. Practices P3,P4,P5,P6,P7. **Score 7** (was 7).
