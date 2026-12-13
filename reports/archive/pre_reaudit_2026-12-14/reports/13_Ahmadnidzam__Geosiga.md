### Jos.js (folder 13_Ahmadnidzam__Geosiga)
Type: git   Parts: BE (Laravel 13 + Blade panel) / mobile (Flutter + geosiga_map package) / tools (Python)   Stack: PHP, Dart   Commit: 5bda8e5 2026-12-13 18:44:49 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I17 | P1,P3,P4,P5,P7 | 9 (5 + 5 - 1) | I17: pengumpulan/geosiga.apk (built APK, ~71 MB) committed. P1: server/routes/api.php:18-66 per-group `throttle` on own API, web.php:82 on login. P3: DeviceController.php:41-51, HazardController.php:77-81, AssistantController.php:16-19, EducationController.php:65-70 (`validate` with bounds, mimes+5 MB). P4: bootstrap/app.php:150-153 central JSON exception rendering + Log::warning/report() (HazardFetcher.php:70, HazardMap.php:86). P5: 95 server test cases / ~297 assertions (e.g. MagmaClientTest.php:43-56), 61 Flutter tests / ~200 expects. P7: api.php:16 /api/health, app.php:143 /up. |

Checked and not counted: I1 (gitleaks hit at google-services.json:18 is a Firebase Android client key, public by design, documented; not a server secret), I6 UNVERIFIABLE (sheet URL `geosigaa.my.id` has no scheme), I8 (osv 0 hits), I9 (docs/keamanan.md has composer/npm audit + OSV results), I10 (semgrep hits are md5 cache key, internal `$guarded=[]`, session cookie env defaults, tooling sleep), I12 (all API/data calls have timeouts, see UNLISTED), I16 (largest file 778 lines).
Not on the checklist (UNLISTED): offline_model.dart:113 1.2 GB model download has no connect/idle timeout; .env.example has APP_DEBUG=true (local template); no CI despite large test suite (P6 missing, P2 missing).

Flags: PROPRIETARY (Firebase Cloud Messaging, optional z.ai API, Google Play Services location; alternatives documented in docs/komponen-dan-lisensi.md)
Strength: Clean service layer with a disciplined MAGMA client (hourly login slot, encrypted cached token, local quotas, Retry-After, timeouts, shape checks) and a large real test suite on both server and app.   Weakness: Built APK committed to the repo; no CI and no security headers.
Confidence: high   Not verified: behaviour at runtime (static review only); live site HTTPS (sheet URL has no scheme); whether `artisan dev` (composer `dev` script, framework skeleton) exists in the pinned Laravel version; I1 call on the Firebase client key and I12 call on the model download are judgment calls for the juror.
