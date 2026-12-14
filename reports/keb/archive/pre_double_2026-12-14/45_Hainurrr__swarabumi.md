### Beduaan Maha (folder 45_Hainurrr__swarabumi)
Type: git   Parts: Laravel fullstack (Heroku, Procfile) + hf-tts-space FastAPI TTS (HF Space Docker)   Stack: PHP Laravel 12 / Blade / Alpine / Vite; Python FastAPI   Commit: 2082cc0 2026-12-13 21:28:28 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S4 | 7 | S2: database/migrations/2026_12_10_112158_create_audio_caches_table.php:14 (table used at app/Services/LocalAiAudioService.php:253); S4: every MAGMA call is in app/Services/MagmaApiService.php:390,535,740 via getBaseUrl() :77 |

Other items: K1 N/A (only caches are stored, in the DB); K2 no (migration present); K3 no (archived snapshot is used only when the fetch fails, and is dated and bannered at layouts/app.blade.php:84; mock mode is bannered "DATA SIMULASI" at :67-69); K4 no (CPD dup_pct=1.9, own code); K5 no (Groq is optional and uses a configurable OpenAI-compatible base URL; HF Inference is optional, with the self-hosted hf-tts-space wired in at LocalAiAudioService.php:307-314); S1, S3, S5, S6 and S7 not found.

Flags: PROPRIETARY (Groq LLM API: not counted; Hugging Face Inference API: not counted)
Strength: MAGMA access is in one service with a cache and fallback chain, and AI/TTS providers can be switched or turned off through config.   Weakness: no compose, CI build/deploy, dependency bot, startup config check or monitoring.
Confidence: high   Not verified: whether the Heroku deployment uses PostgreSQL in practice (target taken from Procfile); BORDERLINE-S2-SINGLE (one own migration file); BORDERLINE-S4-ASSET (WMS legend JSON fetch from the frontend).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
