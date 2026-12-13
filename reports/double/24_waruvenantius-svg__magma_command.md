### NusaCode (folder 24_waruvenantius-svg__magma_command)
Type: git (shallow)   Parts: single Laravel app (web + PWA)   Stack: PHP 8.3 / Laravel 13, Blade, Tailwind CDN, Alpine, Leaflet, minishlink/web-push   Commit: dd25560 2026-12-13 21:46 +0800
Aspect: Implementasi (row 24, live row 23; double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9, I20 | P1, P3, P4, P7 | 5 + 4 - 2 = **7** | I9: DOKUMENTASI.md:153-162 (scan result is a placeholder "isi setelah menjalankan"); I20: composer.json:41-42 `setup` runs `npm install`/`npm run build` with no package.json (and composer.json:50 `test` with no tests/ or phpunit.xml). P1: MagmaController.php:175,234,282 + :320-337 per-IP RateLimiter on all /api routes; P3: MagmaController.php:157-165,219-225,271-273 Validator rules; P4: Log facade MagmaService.php:99,118,186,202 + report($e) + bootstrap/app.php:22-26 central JSON error rendering; P7: bootstrap/app.php:12 `/up` |

Checked "no": I1 (gitleaks 0, placeholders only), I2 (.env.example), I3/I4 (no admin/upload routes), I5 (validation on all POST input), I7 (MAGMA only server-side, MagmaService.php), I8 (osv 0), I10 (semgrep 0), I11/I12 (Guzzle timeout 15 s at MagmaService.php:48, all calls caught + logged), I13 (silent catches are best-effort SW/localStorage work; API failure shows "Cache Terakhir (Mode Demo)"), I14 (?? on every field), I15 (service layer), I16 (index.blade.php 792 code lines), I17, I18 (base URL from env with fallback), I19 (composer.lock). I6 UNVERIFIABLE (no demo URL). No deploy config: P1/P4 judged on the single runnable app. P2 no (CSRF is Laravel default only, no headers).

Flags: NO-HISTORY; DISQUALIFY-REVIEW (MagmaService.php:146-151 tries 3 guessed MAGMA endpoint patterns; committee to check them against the official docs; custom UA and curl RESOLVE override in config/services.php:11-16 after the provider's 403, docs say no bypass attempted); MOCK-DATA (DatabaseSeeder.php:22-29 seeds Inerie as 'waspada' with invented report, data time now()-2h, status 'segarkan', shown on map list without a demo label; a cleanup command exists).
UNLISTED: storage/ dir not committed (fresh clone cannot compile views); trustProxies('*') lets clients spoof IP for the rate limiter; typed string property gets null config if env missing (MagmaService.php:29-30); endpoint-guess loop up to 3 calls per refresh; legacy Console/Kernel.php duplicates schedule.

Strength: clean service layer with token caching, Cache::lock login guard, timeouts, logging, labelled demo fallback; validated and rate-limited public endpoints.
Weakness: no tests/CI, no dependency-scan result, broken skeleton scripts (npm build without package.json), endpoint guessing against MAGMA.
Confidence: medium   Not verified: whether guessed MAGMA endpoints are in the official docs; actual runtime (static review only); P4 relies on a one-line customisation of the framework handler.
