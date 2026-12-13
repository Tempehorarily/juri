### Info Proyek Kanda? (folder 20_westindolie__sigap)
Type: git   Parts: BE (sigap-api, Node 22, no deps) + mobile (sigap_app, Flutter)   Stack: node, flutter   Commit: a4e38ba 2026-12-13 19:05:18 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I2,I13,I16 | P1,P2,P3,P4,P5,P7 | 7 (5 + 5 - 3) | I2: no `.env.example` committed (README `cp .env.example .env`; sigap-api/.gitignore `.env*` excludes it). I13: sigap_app/lib/data/geo_repository.dart:132,149 empty `catch (_) {}`, also core/db.dart:150, tanya_repository.dart:350,353. I16: tanya_screens.dart 860 scc code lines, Dart ~80% of own code. P1: app.js:22-35 limiter applied :362/:347. P2: vercel.json HSTS + nosniff; respond.js:242. P3: validate.js used by handlers app.js:145-322; gemini.js:22 parseTanya. P4: app.js:380-385 central catch + console.error, respond.js:253 sendError. P5: Flutter ~86 cases/268 expects, Node 47 cases/206 asserts on own lib. P7: app.js:119 /api/health. |

Flags: PROPRIETARY (Gemini API server-side, Vercel hosting with documented open-source alternative, Google Maps external link)
UNLISTED: OSRM call inside UI widget (shelter_map_screen.dart:68); per-instance in-memory rate limit trusting X-Forwarded-For; Dart `!` on API fields (kandang_status.dart:92); debug-signed release APK.
Strength: Clean server-side MAGMA proxy with token reuse, login cooldown, timeouts everywhere, stale-cache fallback, strict input validation, rate limiting and substantial real tests in both parts.   Weakness: Missing env template despite docs referencing it, several silently swallowed errors in the app's data layer, one 860-line UI file; no CI.
Confidence: high   Not verified: history (shallow clone); runtime behaviour; I16 threshold near the line (860 code lines by scc --by-file).
