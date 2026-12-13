### NusaCode (folder 24_waruvenantius-svg__magma_command)
Type: git   Parts: fullstack (Laravel + Blade PWA)   Stack: PHP 8.3 / Laravel 13, Blade, Alpine, Leaflet, minishlink/web-push   Commit: dd25560 2026-12-13 21:46:08 +0800
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I20 | P1,P3,P4,P7 | 7 | I9: DOKUMENTASI.md:163 scan result is a placeholder ("isi setelah menjalankan..."); I20: composer.json:36-43 `setup` runs `npm run build` with no package.json, composer.json:48-51 `test` runs `php artisan test` with no tests/phpunit.xml. P1: MagmaController.php:409-418 RateLimiter per IP used at 264/323/371; P3: MagmaController.php:246-254 Validator rules; P4: bootstrap/app.php:20-23 central JSON exception rendering + Log:: in MagmaService.php; P7: bootstrap/app.php:12 `/up` |

Flags: MOCK-DATA (DatabaseSeeder.php:22-29 invented Inerie status marked fresh; badge only in API-failure mode); DISQUALIFY-REVIEW to verify (MagmaService.php:146-151 tries three guessed endpoint paths, skips on 404)
Unlisted: missing storage/ dirs in repo; typed-string TypeError if MAGMA creds unset (MagmaService.php:29-30); trustProxies('*'); dead app/Console/Kernel.php; CDN Tailwind play script + unpinned Alpine.
Strength: Clean service layer with token cache + Cache::lock, 15 s Guzzle timeout, full error handling with demo fallback, validated and rate-limited public endpoints.
Weakness: No tests or CI, no dependency scan result, broken skeleton composer scripts.
Confidence: high   Not verified: whether the guessed MAGMA endpoint paths are in the official docs; that `php artisan dev` exists in Laravel 13; history.


**Ruling 14 Dec:** P1 needs a rate limit on the general API; this team limits only some endpoints. Practices P3,P4,P7. **Score 6** (was 7).


**Strict I13 re-check 14 Dec:** public/sw.js:98 background fetch .catch(() => {}) discards refresh errors silently (strict ruling 14 Dec). Mistakes I9,I13,I20. **Score 5** (was 6).
