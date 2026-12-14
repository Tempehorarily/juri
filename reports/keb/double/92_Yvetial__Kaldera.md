### Spectra (folder 92_Yvetial__Kaldera)
Type: git   Parts: backend (Flask) + frontend (React/Vite PWA)   Stack: Python Flask/SQLAlchemy/APScheduler, React 19/TypeScript/MapLibre   Commit: 55d1aa6 2026-12-13 23:52:43 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 (5 + 2 - 0) | S3: backend/app/__init__.py:56 calls _validate_config, :109-110 RuntimeError on invalid MAGMA_MODE (+ production checks :112-148); S4: all MAGMA calls in backend/app/magma/client.py:203,:356, used via backend/app/utils.py:116 by poller/CLI |

Mistakes checked:
- K1 no: all records (accounts, hikes, plans, check-ins, SOS, push subscriptions) in the SQLAlchemy DB (backend/app/api/account.py:79,169; backend/app/plans/routes.py:102,238,307; backend/app/api/push.py:88); deploy target unknown; only module-level dict is a cache (backend/app/api/analysis.py:39).
- K2 no: models for all tables (backend/app/models.py:37-378), init-db = create_all (backend/app/cli.py:42-47).
- K3 no: no hard-coded volcano status; MAGMA fixtures only in mock mode (backend/app/magma/client.py:433), refused in production (backend/app/__init__.py:119-123) -> Q-B.
- K4 no: CPD dup_pct=0.3 (files=193, measured_lines=31100, 3 duplications), all own code.
- K5 N/A: no proprietary runtime component (OpenFreeMap/OSM tiles, DEMNAS government data with open AWS Terrain Tiles fallback, BMKG/Open-Meteo, standard Web Push/VAPID, configurable SMTP, local scikit-learn).

Practices not earned: S1 (no compose), S2 (create_all, no migrations), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no Sentry/OTel/Prometheus).

Flags: none (no proprietary component).
Strength: one clean MAGMA client (token reuse, retry, rate-limit handling) and a real startup config check that stops the app.
Weakness: no compose, migrations, CI pipeline, dependency bot or monitoring; schema changes rely on create_all.
Confidence: high   Not verified: actual live deploy target and MAGMA_MODE of the live demo (no deploy config; README describes systemd + Caddy VPS; ALLOW_MOCK_IN_PRODUCTION could enable fixtures in production).
