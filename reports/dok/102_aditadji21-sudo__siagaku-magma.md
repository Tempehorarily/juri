### Hamba Allah (folder 102_aditadji21-sudo__siagaku-magma)
Type: git   Parts: backend (Python FastAPI, uvicorn / Cloudflare Python Worker) + static frontend (Leaflet)   Stack: Python, JS   Commit: e35d9e4 2026-12-13 18:25:20 +0700
Aspect: Dokumentasi   Row 102 (live 101)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D10,D11 | Q3,Q7 | 4 | D6: no component list (0 of 5 direct runtime deps have name/version/source/licence). D10: README.md:72 names the font "Barlow", but the app uses Onest (frontend/css/brand.css:3, index.html:67); README.md:80 lists a "demo" badge that backend/domain.py:47-54 never produces; .env.example:2-3 MAGMA_MODE=mock "MODE DEMO" is read by no code and contradicts README.md:14. D11: README.md:90 has a leftover pre-submit TODO ("Sebelum submit ... lalu isi `diperiksa_oleh`"), still undone (peta_krb.json:34,83). Q3: README.md:19-37,54-55 (Docker and Cloudflare deploy with env/secrets). Q7: README.md:23-24,42-44 (concrete errors with fixes, limits). |

Flags: DOC-OUTSIDE-REPO (README.md:27 live URL), PROPRIETARY (Cloudflare Workers/KV/Cron, disclosed at README.md:69)
Strength: The README is short but accurate on run, configuration, MAGMA flow, scans and two deployment paths. Nearly every stated number (crons, tile limits, symbol counts, ports) matches the code.
Weakness: It has no component list, no own-API reference, no diagram, no usage guide and no structure map. A few stale claims (font, demo mode) and one pre-submit TODO are left in.
Confidence: medium   Not verified: whether the Docker/Workers deploys actually work (static only). UNLISTED: Dockerfile:5 copies a requirements.txt that is missing, so the documented `docker build` would fail. This is not counted as D8 because the Dockerfile itself exists. D11 (TODO or honest status note) is borderline, so a hand-check is suggested.
