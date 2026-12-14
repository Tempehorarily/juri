### Kata Ojan Harus Menang (folder 40_KanakaPutra__Hackathon)
Type: git   Parts: fullstack (Laravel)   Stack: Laravel 13 + Livewire 4 + Fortify + Flux, Blade, vanilla JS, Leaflet; SQLite default   Commit: fa0feed 2026-12-13 18:00:20 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S4 | 7 | S2: database/migrations/2026_12_10_000001_add_is_admin_to_users_table.php:14-16 (own migration, users.is_admin used in CreateAdminCommand.php:43,65); S4: all MAGMA calls in app/Services/MagmaService.php:85-87, 1290-1293, base URL :1315, no other own file calls the MAGMA host |

Mistakes checked: K1 no (accounts in DB, target unknown, no in-memory user store); K2 no (all used tables have migrations; notification is mail-only); K3 no (config/magma.php holds coordinates only, initial cards show "Menunggu API Resmi MAGMA"); K4 no (CPD dup_pct 0.0, 2 JS files skipped); K5 no (Google satellite tiles cleared by OSM/CyclOSM/OpenTopoMap layer switcher, disaster-map.js:19,81-107; ip-api.com used only without GPS, WindWeatherService.php:191-199; BigDataCloud falls back to coordinate label, :86-110).
Practices not met: S1 (no compose), S3 (no startup config check), S5 (tests.yml test/lint only), S6 (dependabot covers github-actions only), S7 (no metrics/tracing/error tracking).

Flags: PROPRIETARY (Google Maps Platform tiles/links, ip-api.com, BigDataCloud; 0 counted)
Strength: one clean MAGMA client service with config-driven base URL; open basemaps as default.   Weakness: no compose, startup config check, build/deploy pipeline or runtime dependency bot.
Confidence: medium   Not verified: duplication in public/js/mitigation-hub.js and navbar.js (CPD lexical skip); K5 clearance of ip-api/BigDataCloud rests on code fallback rather than a config switch (noted for re-check); S2 rests on a single own migration (BORDERLINE-S2-SINGLE).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
