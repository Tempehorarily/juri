### GEO-SIGAP AI (folder 2_Inkayns__geo-sigap-hackathon-2026)
Type: git   Parts: web (Laravel 13 BFF + Blade/JS) + mobile (Kotlin/Compose)   Stack: PHP, Kotlin, JS   Commit: 22789cd 2026-12-13 10:30:36 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I3,I9,I13,I16,I17 | P3,P4,P7 | 2 (5 + 3 - 6) | I1 web/app/Http/Controllers/Api/MobileAdminAuthController.php:295 (hard-coded super-admin login, auto-reset :299-316) + apk/.../GeoSigapMobileApp.kt:1524 (same login in client UI); I3 web/routes/api.php:55-58 + SecurityVaultController.php:29-72 (unauthenticated vault overwrite/purge), CitizenController.php:131-139, BroadcastController.php:39; I9 no dependency scan in README/SECURITY.md/PDF; I13 secret_vault.php:251-253, MobileAdminAuthController.php:276,328, GeoSigapService.php:71; I16 GeoSigapMobileApp.kt ~2369 code lines = ~40% of Kotlin (5918); I17 apk/GEO-SIGAP.apk, packages/*.zip duplicating source. P3 AdminPanelController.php:165-178 validate(); P4 bootstrap/app.php:26-29 JSON exception rendering + ApiUsageLoggerMiddleware on api group (bootstrap/app.php:21-24); P7 bootstrap/app.php:17 /up |

Flags: CRITICAL-SECURITY (hard-coded admin login in server and mobile client; unauthenticated credential-vault overwrite/purge, citizen delete, live broadcast), PROPRIETARY (Google/Esri map tiles, Fonnte, Twilio, Gmail SMTP), MOCK-DATA (for review: demo dataset served under MAGMA/PVMBG label with current timestamp, magma_client.php:255-279), UNLISTED (TLS verification off at laravel_helpers.php:157, not flagged by pinned semgrep so not I10; MAGMA secret in login query string magma_client.php:86; wildcard CORS; team member personal data in code; unauthenticated GET /api/citizens exposes WA numbers/emails)
Strength: Clean MAGMA server adapter: single-flight token reuse with 1h cooldown, timeouts, stale-cache/snapshot fallback, guarded response mapping (magma_client.php, magma_mapper.php).
Weakness: All operational API routes (vault, citizens, broadcast) are public, plus a hard-coded super-admin backdoor login; only template tests, no CI.
Confidence: high   Not verified: scc per-file code lines (pinned scc.json has no per-file data; I16 estimated from non-blank non-comment lines, margin is large); runtime behaviour; git history (not needed).
