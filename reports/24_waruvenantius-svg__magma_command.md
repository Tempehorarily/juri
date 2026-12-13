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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 5 -> 7.** Mistakes now: I9,I20. Practices now: P1,P3,P4,P7. Flags: MOCK-DATA,DISQUALIFY-REVIEW. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Single Laravel app at repo root serves the live app. No railway/vercel/render/Procfile/Dockerfile; deploy steps only in DOKUMENTASI.md:121-126 ('Arahkan domain ke document root pada folder public/'). Demo URL cell is the GitHub repo link.

- I1: no -> no (same). gitleaks.json = [] (0 hits); .env.example only empty/placeholder values (MAGMA_SECRET_KEY=your_..., DB_PASSWORD empty, APP_KEY empty); config/services.php:7 uses env(); no demo login (email+password) in README.md/DOKUMENTASI.md; no hard-coded password/key in app/config/database/public/resources (grep).
- I13: yes -> no (changed). public/sw.js:98 .catch(()=>{}) is the background refresh in strategiStatis (static assets only, sw.js:138-144 routes /api/ and navigation elsewhere); the cached asset is served regardless, so this is best-effort cache work, not hidden data failure. layouts/app.blade.php:165 SW pre-registration, error already logged at :128-131 and rethrown. index.blade.php:744 location POST to own API is best-effort side work (nothing shown to user depends on it); :325/:333 localStorage. MAGMA data path MagmaService.php:172-205 logs (Log::warning/error) and falls back to modeDemo, which the UI labels ('Cache Terakhir (Mode Demo)', index.blade.php:22). sw.js:115-121 API offline returns 503 with error message.
- P1: no -> yes (changed). The team's own inbound API is exactly the three routes in routes/web.php:11-15 (/api/push/subscribe, /api/push/update-lokasi, /api/push/uji); every one is per-IP rate limited via RateLimiter in MagmaController.php:320-337, applied at :175 (10/min), :234 (30/min), :282 (3/min), returning 429. Not login-only (there is no login). HTML page routes (web.php:6-9) are not limited.
- P2: no -> no (same). No security headers set anywhere in app/, bootstrap/app.php, public/index.php, config/ (grep header/CSP/X-Frame: only outbound Guzzle headers in MagmaService.php). CSRF is only Laravel's default web-group middleware (token sent from app.blade.php meta tag) = framework default.
- P4: yes -> yes (same). Central handler: bootstrap/app.php:20-24 withExceptions shouldRenderJsonWhen(api/* or expectsJson) gives consistent JSON errors for the API; logging: Log:: in MagmaService.php:99,114,118,125,186,194,202,352,399 and report($e) in MagmaController.php:200,332.
