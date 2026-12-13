### Hamba Allah (folder 102_aditadji21-sudo__siagaku-magma)
Type: git   Parts: Python FastAPI backend (Cloudflare Python Worker / uvicorn) + vanilla JS PWA frontend   Stack: python, JS (Leaflet)   Commit: e35d9e4 2026-12-13 18:25:20 +0700
Aspect: Implementasi (row 102, live row 101)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16,I20 | P2,P3,P5,P6,P7 | 8 (5 + 5 - 2) | I16: frontend/js/app.js 873 scc code lines, JS ~40% of own code. I20: Dockerfile:5-6 COPY/pip install requirements.txt, file not in repo (README documents `docker build`). P2: backend/app.py:58-77 CSP/nosniff/Referrer/Permissions headers, live via wrangler.jsonc -> worker_entry.py -> backend.app. P3: app.py:92-93,118 lat/lon bounds, app.py:85-89 code check. P5: tests/test_aturan.py 12 cases, 29 asserts. P6: .github/workflows/uji.yml pytest + pip-audit/npm audit. P7: app.py:196 /health. |

Not counted: P1 (app.py:54,65-72 limit covers only 3 per-point endpoints, not the general API: borderline); P4 (logging is there but there is no central error handler). I13 no: domain.py:244 swallows my-location failure without a log, but the main zone comes from WMS, and if that also fails the UI shows "belum bisa dicek" (app.js:465). I18 no: wms.py:17 hard-codes the public PVMBG WMS endpoint (public endpoint, per ruling). I10 no: semgrep innerHTML hits at app.js:800 and 824 use constant SVG args.

Flags: PROPRIETARY (Cloudflare Workers/KV/Cron for the live demo; disclosed in README, approval not shown)
UNLISTED: the rate-limit dict is never pruned; static assets served by ASSETS get no security headers; MAGMA_MODE in .env.example is unused.
Strength: Clean layered backend (routes/domain/client/store/runtime) with timeouts, error mapping, server-only MAGMA token reuse, real tests and CI with a dependency audit.
Weakness: The Docker path is broken (requirements.txt is missing), and the 870-line single frontend file.
Confidence: medium (P1 is borderline)   Not verified: runtime behaviour on Workers, history (shallow clone), whether the live app matches this commit.


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: frontend/sw.js:64 (tileCacheFirst): the service worker (registered at frontend/js/app.js:118) explicitly fetch()es external hosts routed to it at frontend/sw.js:75 (*.tile.openstreetmap.org tiles, magma.esdm.go.id/storage/, vsi.esdm.go.id/data/api/files/) with no signal/AbortController timer; browser fetch has no default timeout, so per clarification (b) an explicit SW fetch of external tiles without a timer is I12. Backend calls are all timed: runtime.py:136-139 (Worker fetch with AbortController + setTimeout), runtime.py:161,183 (httpx timeout), callers magma.py:84,105,127 and wms.py:86,162 pass timeout 15/20. Other browser fetches (app.js:134,146, papan.js:51,87,94,135) go to the team's own /api.
**Nilai Implementasi: 8 -> 7.**


## I12 strict re-audit (14 Dec 2026)
I12 changed yes -> no: no: only untimed external call is a tile/asset pass-through (service worker or per-tile map protocol), excluded by the tile ruling; see notes. All other external calls are timed (see the sweep evidence in notes).
**Nilai Implementasi: 7 -> 8.**
