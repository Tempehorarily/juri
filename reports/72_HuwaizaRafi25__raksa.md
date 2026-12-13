### RAKSA रक्षा (folder 72_HuwaizaRafi25__raksa)
Type: git   Parts: fullstack (Laravel web + API; Android app is a separate repo, only its APK is committed)   Stack: PHP 8.5 / Laravel 13, Blade, Vite, Alpine, MapLibre   Commit: 9bfa8b6 2026-12-13 23:32:22 +0700
Aspect: Implementasi (row 72, live row 71)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I16,I17 | P1,P2,P3,P5,P6,P7 | 7 (5 + 5 - 3) | I9: README.md §8.8 has only `<isi hasil>` placeholders and the linked docs/DEPENDENSI.md is missing. I16: app/Services/Magma/MagmaSyncService.php has 962 scc code lines (PHP is 56% of the code). I17: docs/raksa-sentinel/app-release.apk (built APK, 2 MB). P1: routes/api.php:19 `throttle:120,1` on the whole API group. P2: bootstrap/app.php:17 plus app/Http/Middleware/SecurityHeaders.php:17-30. P3: FormRequests, e.g. LocationAuditController.php:91 and AuditLocationRequest.php:27-34. P5: about 110 PHP test methods with 197 asserts, plus about 43 JS tests. P6: .github/workflows/tests.yml runs npm test and php artisan test. P7: bootstrap/app.php:14 `/up`. |

Flags: PROPRIETARY (optional Esri World Imagery basemap, resources/js/maps/basemap.js:38; OSM and OpenTopoMap alternatives are documented)
Strength: Strong upstream layer. ResilientUpstreamProxy has a timeout, a single-flight lock, a 429 cooldown and stale serving with a freshness label. All MAGMA calls are server-side. FormRequest validation, a global throttle, security headers and real tests run in CI.
Weakness: There is no central error handler (the withExceptions closure is empty, so P4 = no). One 962-line sync service. A built APK is committed. The dependency-scan section is unfilled.
Confidence: high   Not verified: the live deploy config (Caddy/Supervisor are mentioned but not in the repo), and whether the tests pass (static review only). History: shallow clone.
Unlisted: README has many unfilled placeholders (§8, §13). It links docs/DEPENDENSI.md and docs/PENGGUNAAN_AI.md, which are missing. README §7.4 run steps point to mock-magma-provider-main, which is a separate repo.


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: resources/js/simulation/dem.js:11 browser fetch(url, { signal }) of external DEM tiles https://tiles.mapterhorn.com (URL built at dem.js:7, called via loadLand from sims.js:68 with signal from simulation/index.js:137/155). That AbortController is only aborted when the user starts a new run; there is no timer, and browser fetch has no default timeout. All PHP server calls use Laravel Http (explicit timeouts at ResilientUpstreamProxy.php:97, MagmaTokenManager.php:94, MagmaClient.php:239, OfficialTileStore.php:45, BmkgWarnings.php:47, QuestionReader.php:264, GroundedExplainerService.php:127, DrillService.php:60; Http::pool calls inherit the 30 s Laravel default), so the server side is clean.
**Nilai Implementasi: 7 -> 6.**
