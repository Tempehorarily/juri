### HADASAN (folder 108_IkhsanDimas__magma)
Type: git (shallow, 1 commit)   Parts: Laravel backend + static JS frontend (Blade view)   Stack: PHP 8.3 / Laravel 13, vanilla JS, Leaflet   Commit: cfd6c2d 2026-12-13 23:28:10 +0700
Aspect: Implementasi   Row: 108 (live 107)   Deploy: vercel.json (vercel-php, all routes -> api/index.php)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16,I17 | P4,P5,P7 | 6 | I16: public/js/app.js 1165 scc code lines, JS 26.1% of scc total (25.2% after exclusions); I17: public/build/ vite output committed; P4: bootstrap/app.php:18-21 central JSON exception rendering + Log::error MagmaApiService.php:144,154; P5: 28 test cases / ~58 assertions (tests/Feature/VolcanoApiTest.php, tests/Unit/MagmaAuthServiceTest.php); P7: bootstrap/app.php:13 health '/up' |

Flags: MOCK-DATA (public/js/data.js seed volcano statuses/history shown when the API yields no usable data, with apiError=false and "Live" label: app.js:437-447, 585-589; VolcanoSeeder.php fabricated levels served as historical_database fallback), NO-HISTORY
Strength: Clean server-side MAGMA integration: service layer, cached token (55 min), timeouts, logged fallback chain, env-based config, real feature/unit tests.
Weakness: Fake seed data can be shown as "Live"; 1165-line monolithic app.js; build output committed; no rate limiting, security headers or CI.
Confidence: medium   Not verified: I16 share is borderline (~25%, depends on exclusions); P4 relies on the framework handler configured for JSON; I9 accepted from a committed composer audit file (security-audit-report.json) not referenced in README; whether /api/gunungapi/{code} (MagmaApiService.php:77) is an official MAGMA endpoint.

UNLISTED: raw exception messages returned to clients (VolcanoController.php:43 etc.); usleep-based throttle blocks request workers (MagmaApiService.php:169-180); feature tests likely out of date with index response shape; test HTML pages in public/; 42 unused archived images committed.
