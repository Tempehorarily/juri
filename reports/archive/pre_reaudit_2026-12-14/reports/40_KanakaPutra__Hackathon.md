### Kata Ojan Harus Menang (folder 40_KanakaPutra__Hackathon)
Type: git (shallow)   Parts: fullstack (Laravel + Blade/JS PWA)   Stack: PHP Laravel 13, Livewire 4, Fortify, Leaflet, Vite-plus   Commit: fa0feed 2026-12-13 18:00:20 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I13,I16 | P3,P4,P5,P6,P7 | 5 + 5 - 3 = **7** | I9: README.md is the only doc and has no dependency scan result. I13: app/Services/MagmaService.php:1308 `catch (Throwable) { return null; }` around the MAGMA GET, no log (also :121, WindWeatherService.php:61,170,235). I16: MagmaService.php ~1164 code lines = 30% of own non-test PHP (3831). P3: MitigationController.php:55-59, WindStatusController.php:18-22, ChatController.php:13-15. P4: bootstrap/app.php:22-25 JSON handler for api/* + Log::warning MagmaService.php:442, ChatService.php:475. P5: 29 own tests / ~226 assertions (tests/Feature/MitigationTest.php etc., Http::fake). P6: .github/workflows/tests.yml:34 `composer ci:check` (pint, phpstan, tests). P7: bootstrap/app.php:13 `/up`. |

Flags: PROPRIETARY (Google Satellite tiles public/js/disaster-map.js:81, Google Maps links in VolcanoProximityAlert.php:99-104), NO-HISTORY (shallow clone)
Unlisted: no inbound rate limit on api/mitigation/* and api/weather/* (only api/chat throttled); ip-api.com over plain http; dead code (AdminRegisterController, unrouted views); client `.catch(() => [])` in navbar.js:159.
Strength: Clean service layer for MAGMA: token cached with lock and cooldown, 10 s timeouts, every response shape-checked, and real feature tests with HTTP fakes running in CI.
Weakness: Outbound failures are swallowed without logging. MagmaService is a 1500-line god class. No dependency-scan evidence in the docs.
Confidence: medium   Not verified: per-file scc code lines (counted with a line counter calibrated to the scc total). I16 relies on excluding tests (with tests it is 22%). P4 is borderline: it is Laravel's own handler, configured by the team. Git history is not available.
