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
