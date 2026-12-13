### Baru Selesai UAS Berangkat Ke Bandung (folder 68_ZimrionVarethos__wero)
Type: git (shallow)   Parts: web (Next.js API + dashboard, Vercel) / mobile (Flutter) / Supabase SQL   Stack: Next.js 16 + TS, Flutter/Dart, Supabase/PostGIS   Commit: d1435a4 2026-12-13 22:20 +0700
Aspect: Implementasi   Row 68 (live 67)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I12,I13,I17,I18 | P2,P3,P4,P5,P6 | 6 | see below |

Mistakes:
- I12: web/src/app/api/bmkg/cron/route.ts:28-34 fetch to BMKG with no timeout (every other outbound call has AbortSignal.timeout; borderline, one call).
- I13: lib/services/bmkg_alert_service.dart:80,97 `catch (_) {}` on BMKG fetch failures, :111 returns [] -> lib/screens/statistics_screen.dart:132-138 shows "Belum ada gempa" empty state instead of an error.
- I17: web/public/wero.apk (built APK, 77 MB) and web/public/app/ (Flutter web build output) committed.
- I18: web/src/lib/magma/client.ts:7 MAGMA base URL hard-coded, no override.

Practices:
- P2: web/next.config.ts:9-14 security headers on all paths (deployed Next app, docs/DEPLOYMENT.md:4 Vercel root = web).
- P3: web/src/lib/admin/evac-input.ts:24-43 typed validator with bounds, used at api/shelters/route.ts:52.
- P4: central errorResponse web/src/lib/admin/session.ts:127-138 with console.error, used across routes.
- P5: web/tests 45 cases / 147 asserts on own modules; test/*.dart ~60 cases / 277 expects.
- P6: .github/workflows/build_ios.yml flutter analyze + flutter test.
- Not P1 (rate limit only on assistant chat and geocode), not P7 (no health route).

Flags: PROPRIETARY (Firebase FCM, optional Mapbox, optional Gemini; OSS defaults documented), NO-HISTORY
Unlisted: /api/demo/credentials gives the shared citizen demo login to any visitor (deliberate, from env, not in repo); duplicate Android MainActivity packages; some routes keep SQL inline.
Strength: careful server-side MAGMA integration (shared PG cache, token reuse, lease, budget, shape-checked normalisation), RLS, auth on every admin route, real tests.
Weakness: committed build artefacts (APK, Flutter web build), a hard-coded MAGMA base URL, silent BMKG fallback to empty list in the app.
Confidence: medium (I12 rests on a single cron call)   Not verified: history (shallow), runtime behaviour, deploy settings beyond docs.
