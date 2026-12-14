### Beduaan Maha (folder 45_Hainurrr__swarabumi)
Type: git   Parts: Laravel fullstack (root) + hf-tts-space (FastAPI TTS, Docker)   Stack: PHP Laravel 12, Blade/Alpine/Tailwind/Vite, PostgreSQL, Python FastAPI   Commit: 2082cc0 2026-12-13 21:28:28 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D2,D6 | Q2,Q3 | 5 | D2: hf-tts-space/README.md:1-17 has no install/run command for the TTS service (the root README.md:87-106 also has no local serve command); D6: SBOM README.md:211-242 covers 3/9 direct runtime deps (33%), and the hf-tts-space/requirements.txt:2-7 Python deps are missing; Q2: README.md:67-76 route table + params :27,:30,:73, example :182-183; Q3: README.md:110-184 Heroku guide |

Flags: DOC-OUTSIDE-REPO (README.md:192 Google Drive demo material, :191 live app)
Strength: Accurate, thorough README. SBOM versions match the lock files, the route table matches routes/web.php, and the MAGMA usage, scan results and Heroku deploy are all documented.
Weakness: The hf-tts-space service has no install/run steps, and none of its Python dependencies are in the component list. There is no diagram, usage walkthrough, structure map or limitations section.
Confidence: medium   Not verified: whether hf-tts-space counts as a runtime part (README.md:251 calls it self-hosted reference code; production TTS is on Modal.com). If it does not, D6 and probably D2 become no (score 7). PRODUCT.md (with the impeccable AI-skill marker at PRODUCT.md:3) is treated as an AI-assistant file. If it counted as documentation, PRODUCT.md:71 "32 test / 278 assertions" vs README.md:207 "50 passed / 576" would be D10. Assertion count of 576 not checked statically.
