### Velography (folder 81_RyzzUnavailable__loka)
Type: git   Parts: fullstack (Express server + vanilla JS PWA)   Stack: Node 26, Express 5, Leaflet   Commit: fd80961 2026-12-14 02:35:53 +0800
Aspect: Implementasi   Row: 81 (live 80)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16 | P1,P2,P4,P5,P7 | 9 | I16: public/app.js 1044 scc code lines (JS ~100% of own code). P1: src/app.js:196 + src/keamanan.js:75-104 (per-IP 120/min on all /api). P2: src/app.js:189 + src/keamanan.js:53-71 (CSP, XFO, nosniff, HSTS...). P4: src/app.js:262 -> src/keamanan.js:126-133 central handler, fixed-text log() in src/magma.js:158. P5: 59 test files, ~883 cases, ~4503 asserts (node:test, imports src/*). P7: src/app.js:233 /api/health used by fly.toml checks and Dockerfile HEALTHCHECK. Deploy: Dockerfile + fly.toml. |

M = 1, P = 5 -> 5 + 5 - 1 = 9.

Not mistakes (checked): gitleaks 0, semgrep 0, osv 0 (67 pkgs in package-lock.json); .env.example present; MAGMA only server-side (src/magma.js) with token reuse, AbortSignal.timeout(15000), 401/403/429 handling, shape checks (punyaIsi/daftarValid) before caching; no admin/upload; https URL; npm audit result in docs/DOKUMENTASI.md:190; lockfile + npm ci; entry points resolve.
Missing practices: P3 (no request schema; server takes no input), P6 (no CI; only a commit-msg hook).

Flags: none
Unlisted: in-memory rate limiter (single machine, documented); public/app.js:1220 laporan fetch returns silently on non-OK (old data kept and marked stale, otherwise "Rekomendasi belum tersedia").
Strength: clean layered server (service/cache/scheduler/security middleware), careful MAGMA handling and a very large real test suite.   Weakness: one oversized client file (public/app.js) and no CI.
Confidence: high   Not verified: test pass status (not run), runtime behaviour of the live app; P5 counts are grep-based approximations (far above the threshold).


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: yes: public/sw.js:226-235 tanganiTile() fetches tile.openstreetmap.org tiles (HOST_TILE sw.js:35, strategy at :97) via sw.fetch (:299) with no timer; only the API strategy races a timeout (:262). Same class as row 25 (service-worker passthrough of external tiles).
**Nilai Implementasi: 9 -> 8.**


## I12 strict re-audit (14 Dec 2026)
I12 changed yes -> no: no: only untimed external call is a tile/asset pass-through (service worker or per-tile map protocol), excluded by the tile ruling; see notes. All other external calls are timed (see the sweep evidence in notes).
**Nilai Implementasi: 8 -> 9.**
