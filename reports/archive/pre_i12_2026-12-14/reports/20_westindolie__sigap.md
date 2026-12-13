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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 7 -> 8.** Mistakes now: I2,I16. Practices now: P1,P2,P3,P4,P5,P7. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: sigap-api on Vercel: sigap-api/vercel.json (rewrites /api/:path* -> api/index, headers, functions api/index.js) + sigap-api/api/index.js:3 imports createApp from ../lib/app.js; sigap-api/README.md:29 'Produksi: https://sigap-api-six.vercel.app'; app default sigap_app/lib/core/config.dart:7 points to that URL. sigap_app is the Flutter APK client (released via GitHub releases).

- I1: no -> no (same). reports/tool_output/20_westindolie__sigap/gitleaks.json = [] (0 hits); no .env committed; sigap_app/lib/core/config.dart:1-8 holds only own API URL; sigap-api/lib/app.js:86-91 MAGMA creds from env; README.md:45-50 'Demo cepat untuk juri' has no login (app has no login); grep of *.md for password/demo: none
- I13: yes -> no (changed). Old sites re-read: geo_repository.dart:132 offline-photo fallback returns null -> widgets/geo_cards.dart:62,73,96 shows visible 'Foto tidak bisa dimuat / Ketuk untuk coba lagi' (visible error state); geo_repository.dart:149 _saveImage is best-effort offline cache write (comment 'simpanan offline opsional'); core/db.dart:150 skips a corrupt cached status row (cache read, no fake data); tanya_repository.dart:350,353 one-time migration of legacy history rows (cleanup/migration side work). Other catches checked: magma_repository.dart:216 BMKG weather warnings -> [] only hides an optional enrichment card (detail_screen.dart:245-248 'hanya muncul jika ada peringatan'); backend service.js:277-281 settle() -> null fields mean 'unknown' (in_volcano_zone/radius_km null, decision fails safe per README), bmkg.js/cadangan.js fallbacks end in 502 when all sources fail (cadangan.js:123, bmkg.js:86-89). No swallow that presents empty/fake data as real.
- P1: yes -> yes (same). deployed sigap-api: sigap-api/lib/app.js:22-35 createRateLimiter; app.js:97 allow = 60/min/IP applied to all GET routes at app.js:361-363 (429); app.js:98 allowAi 10/min applied to POST /api/tanya at app.js:347-349. Note: in-memory per serverless instance.
- P2: yes -> yes (same). sigap-api/vercel.json headers for source '/(.*)': Strict-Transport-Security max-age=63072000 and X-Content-Type-Options nosniff (deploy config actually used, Vercel production per README.md:29); also sigap-api/lib/respond.js:28 sets X-Content-Type-Options nosniff on every JSON response.
- P4: yes -> yes (same). deployed sigap-api: app.js:340-385 handle() wraps all routes in one try/catch; app.js:380-382 console.error for 5xx (message only, deliberate); app.js:384 sendError -> respond.js:39-50 consistent error body + status + Retry-After.
