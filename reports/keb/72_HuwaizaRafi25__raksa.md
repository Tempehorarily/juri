### RAKSA रक्षा (folder 72_HuwaizaRafi25__raksa)
Type: git   Parts: fullstack Laravel (web + API + Reverb); Android app and mock server not in repo   Stack: PHP 8.5 / Laravel 13, Blade/Vite/Alpine/MapLibre, MySQL, Redis   Commit: 9bfa8b6 2026-12-13 23:32:22 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S4 | 7 | S2: database/migrations/2026_12_11_100950_create_volcanoes_table.php:11, 2026_12_11_100954_create_device_subscriptions_table.php:11 + alter migrations (11 own); S4: app/Services/Magma/MagmaClient.php:20-300 + MagmaTokenManager.php:89-99, callers use MagmaClient, no other own MAGMA calls |

Checked, not mistakes: K1 no (subscriptions in MySQL via Eloquent, DeviceSubscriptionController.php:45); K2 no (migrations for every model table); K3 no (volcano_reference.json has no status; MagmaSyncService.php:860-882 sets level null until official report); K4 no (CPD dup_pct=1.1); K5 no (Esri World Imagery basemap.js:38 is an optional basemap, OpenFreeMap/OSM/OpenTopoMap wired at basemap.js:39-40,69, default 'raksa').
Not earned: S1 (no compose), S3 (no startup config check, AppServiceProvider boot empty), S5 (tests.yml test-only, no artefact/deploy), S6 (no Dependabot/Renovate), S7 (no Sentry/OTel/metrics).

Flags: PROPRIETARY (Esri World Imagery, not counted), PARTIAL-SOURCE (Android app and Node mock server described in README.md:430-431 are not submitted)
Strength: clean MAGMA client layer and versioned migrations for every table.   Weakness: no compose, deploy pipeline, startup config check or monitoring.
Confidence: high   Not verified: the unsubmitted Android app and mock server; deploy target (no deploy config).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
