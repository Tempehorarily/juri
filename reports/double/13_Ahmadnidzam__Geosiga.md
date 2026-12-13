### Jos.js (folder 13_Ahmadnidzam__Geosiga)
Type: git   Parts: server (Laravel 13 API + BPBD panel), mobile (Flutter), tools (Python asset builders)   Stack: PHP/Laravel, Dart/Flutter, MariaDB   Commit: 5bda8e5 2026-12-13 18:44:49 +0700
Aspect: Implementasi (double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I12, I17 | P1, P3, P4, P5, P7 | 8 | I12: mobile/lib/features/assistant/offline_model.dart:113 (model download, no timeout); I17: pengumpulan/geosiga.apk (71 MB built APK); P1: server/routes/api.php:18,29,38,45,55,58 throttle on every API group; P3: HazardController.php:43, DeviceController.php:23, Pemda/EducationController.php:65; P4: bootstrap/app.php:20-22 + Log::warning HazardMap.php:86, report() HazardFetcher.php:69; P5: 96 server tests/~298 asserts, 61 Flutter tests/~200 expects; P7: routes/api.php:16 -> HealthController.php:10 |

Not counted: I1 (gitleaks hit is Firebase Android client config, public by design), I7 (MAGMA only in server MagmaClient.php; app calls own server only), I8 (osv 0), I9 (docs/keamanan.md has composer/npm audit + OSV), I13 (catches log/record, or fallbacks are marked offline/stale), I16 (largest file 778 raw lines), P2 (only one nosniff header on one download; CSRF is framework default), P6 (no CI).
I6 UNVERIFIABLE: sheet APP_URL "geosigaa.my.id" has no scheme.

Flags: PROPRIETARY (Firebase Cloud Messaging push, z.ai online AI; record only)
Strength: Clean service layer with a careful MAGMA client (one login/hour, token cache, local quotas, Retry-After, timeouts), per-group throttles, request validation everywhere, and a large real test suite.
Weakness: Built 71 MB APK committed to the repo; the 1.2 GB offline model download has no timeout; no CI.
Confidence: high (I12 is borderline: a single large-download call without timeout; every other outbound call has one)
Not verified: deploy setup (no deploy config in repo; server assumed to run the live app per bootstrap/app.php:17 comment), history (shallow clone), HTTPS of the live URL.
