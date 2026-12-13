### Beduaan Maha (folder 45_Hainurrr__swarabumi)
Type: git   Parts: Laravel fullstack (Blade + Alpine/Vite) + hf-tts-space (Python FastAPI TTS)   Stack: PHP 8.2 / Laravel 12, JS, Python   Commit: 2082cc0 2026-12-13 21:28:28 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16,I19 | P1,P3,P5,P7 | 6 | I13: app/Services/MagmaApiService.php:847,1183,1218 `catch (Throwable)` with fallback and no logging; resources/js/config/wms-layers.js:282 `catch { return null; }`. I16: resources/js/modules/broadcast-studio.js has 1081 scc code lines, 31% of JS. I19: hf-tts-space/requirements.txt has no versions at all and no lockfile. P1: routes/web.php:19-33 `throttle` on 4 of 5 JSON endpoints. P3: FormRequests in app/Http/Requests/* used by every controller. P5: 48 non-template tests, about 467 assertions, using Http::fake against own services. P7: bootstrap/app.php:11 `/up`, hf-tts-space/app.py:185 `/health` |

Flags: PROPRIETARY (Groq Cloud, Modal.com, Heroku; alternatives documented in the README)
Strength: A clean service layer. MAGMA calls are server-side only, with a token lock and cooldown, timeouts on every call, a 429/Retry-After fallback and stale/snapshot tiers. The JSON is normalised and checked, and the tests are thorough.
Weakness: Several silent catch-and-fallback blocks in the service and client data code. One 1000+ line Alpine component. The Python TTS part has no dependency pins.
Confidence: medium   Not verified: git history (shallow clone). P1 is borderline because GET /api/lokasi-saya has no throttle. Whether hf-tts-space is a deployed runtime part: the README says it is reference code run on Modal, and I19 depends only on this part.
UNLISTED: APP_DEBUG=true in .env.example; the TTS server's auth fails open when TTS_SHARED_SECRET is unset; composer.json still carries the skeleton name.


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 6 -> 7.** Mistakes now: I16,I19. Practices now: P1,P3,P5,P7. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Root Laravel app on Heroku: Procfile:1 'web: vendor/bin/heroku-php-apache2 public/' (APP_URL herokuapp.com). hf-tts-space (FastAPI, Dockerfile) is an auxiliary TTS backend called server-side; it has no rate limit, headers or handler either, so it changes nothing.

- I1: no -> no (same). gitleaks single hit resources/js/modules/emergency-guide.js:2 is a localStorage key name (generic-api-key false positive); .env.example secrets empty; app has no login, no demo credentials in README.md/PRODUCT.md/AGENTS.md
- I13: yes -> no (changed). Old sites re-read: app/Services/MagmaApiService.php:847 date-parse fallback keeps the raw local_datetime string for display (:839, :855), not a hidden failure; :1183 token-expiry parse fallback and :1218 Retry-After parse default are internal timing values, nothing user-facing; :132 LockTimeoutException returns the cached token (internal); resources/js/config/wms-layers.js:282 legend-color fetch is optional enrichment (volcano-map.js:343-344 keeps static zone colors). All upstream catches log and use labelled fallbacks: MagmaApiService.php:394-400, :536, :741-748 Log::warning; LocalAiAudioService.php:358-380, :779-795 Log::warning; DisasterEducationService.php:189-205 Log::warning. Client data-fetch catches show errors: volcano-map.js:999-1000 hazardCheckError, hoax-shield.js:318-320 errorMessage, education-hybrid.js:421-425 static fallback or error message. Remaining JS catches are localStorage/speech/clipboard side work.
- P1: yes -> yes (same). routes/web.php:19-33 per-route throttle middleware on POST /siaran/terjemah (20/min), GET /audio/{hash} (30/min), POST /perisai-hoaks (15/min), POST /api/education/ask (15/min) in the deployed Heroku app; not login-only (no login exists). Gap: GET /api/lokasi-saya (routes/web.php:17) is unthrottled.
- P2: no -> no (same). bootstrap/app.php:13-15 middleware only trustProxies; no security-header middleware; public/.htaccess (used by heroku-php-apache2) has only Laravel default rewrites, no Header directives; only X-Content-Type-Options on the audio response (BroadcastController.php:72), not general; CSRF is Laravel framework default only
- P4: no -> no (same). Logging present (Log::warning in services, e.g. MagmaApiService.php:395) but no central error handler: bootstrap/app.php:16-18 withExceptions body empty; no app/Exceptions handler; hf-tts-space/app.py has no exception handler


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: yes: public/sw.js:131 fetch(request) for unpkg.com Leaflet CDN assets (hostname check :124) in a cache-first handler with no timer; browser fetch has no default timeout. Same class as row 25 (service-worker passthrough to an external host).
**Nilai Implementasi: 7 -> 6.**


## I12 strict re-audit (14 Dec 2026)
I12 changed yes -> no: no: only untimed external call is a tile/asset pass-through (service worker or per-tile map protocol), excluded by the tile ruling; see notes. All other external calls are timed (see the sweep evidence in notes).
**Nilai Implementasi: 6 -> 7.**
