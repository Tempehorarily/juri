### Spectra (folder 92_Yvetial__Kaldera)
Type: git   Parts: backend (Flask/Python) + frontend (React/Vite PWA)   Stack: python, node   Commit: 55d1aa6 2026-12-13 23:52:43 +0700
Aspect: Implementasi (row 92, live row 91)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I19 | P1,P2,P3,P4,P5,P7 | 8 (5 + 5 - 2) | I8: osv requirements.txt aiohttp 3.9.5 (transitive via pywebpush, runtime) HIGH e.g. GHSA-24c4-3p7v-29cm; I19: requirements.txt has only >= ranges, no Python lock. P1: config.py:189 RATELIMIT_DEFAULT 200/min via extensions.py:42 + __init__.py:60, plus per-route limits; P2: __init__.py:258-269 security headers + HSTS; P3: security/validators.py pydantic StrictModel used in plans/routes.py:65, account.py:158; P4: __init__.py:214-254 central error handlers with logging at :253; P5: 93 pytest cases/319 asserts + 77 vitest cases/226 expects; P7: api/health.py:22 |

There is no deploy config in the repo. README §7 documents gunicorn, systemd and nginx for the Flask backend, so P1, P2 and P4 are taken from the backend as the wired runnable part.

Flags: none
Strength: The MAGMA client is careful. It logs in only on the server, reuses the token, re-logs once on a 401, handles 429 with Retry-After, uses backoff, and sets timeouts everywhere. The API serves cached data with stale markers. Validation uses strict pydantic schemas, there is a global rate limit, and there are many real tests.
Weakness: The Python dependencies are not pinned or locked, and osv resolves to an aiohttp with HIGH advisories. The README claims pip-audit is clean. There is no CI.
Unlisted: stdlib xml.etree parses the MAGMA CAP feed (semgrep use-defused-xml, cap.py:5). `.env.example` sets `MAGMA_MODE=demo`, which the app rejects; the README documents the fix.
Confidence: high   Not verified: The aiohttp version is osv's resolution of an unpinned range, not an installed version. Whether the deployed server uses the README gunicorn/nginx setup. Whether the local seed-demo manager login in the README (README.md:274, .local domain) works on the live app; it was not counted as I1.


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: frontend/src/offline/package-manager.ts:45 browser fetch of external TileJSON https://tiles.openfreemap.org/planet (line 7) and :81 fetch of each external OpenFreeMap tile URL, both with only an optional `signal`; the only caller frontend/src/pages/offline-packages-page.tsx:39 passes no signal, so there is no timer-based timeout (browser fetch has none by default). Other external calls do have timeouts: shared httpx.Client timeout backend/app/http.py:28, MAGMA client.py:206,361, terrain.py:197,209, bmkg.py:51, openmeteo.py:75, weather_client.py:161, push/sender.py:62; frontend apiFetch (own backend) AbortController services/api.ts:86.
**Nilai Implementasi: 8 -> 7.**
