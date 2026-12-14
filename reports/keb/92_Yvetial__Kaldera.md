### Spectra (folder 92_Yvetial__Kaldera)
Type: git   Parts: backend (Flask) + frontend (React/Vite PWA)   Stack: Python Flask/SQLAlchemy, React/TypeScript/MapLibre   Commit: 55d1aa6 2026-12-13 23:52:43 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 | S3: backend/app/__init__.py:56 (_validate_config at create_app), :140-148 raises on missing MAGMA_APP_ID/SECRET_KEY in production, :112-118 weak SECRET_KEY; S4: all MAGMA calls in backend/app/magma/client.py:204, :356-358, others via utils.py:116 get_magma_client |

Checked, no mistake: K1 (user data in SQLAlchemy tables, models.py:247-378; in-memory dicts are a counter and a cache), K2 (ORM models define all tables, models.py:37-378 + create_all), K3 (status.ts is a label map; fixtures only in mock mode, production refuses mock, __init__.py:119-123), K4 (CPD dup_pct 0.3%), K5 N/A (no proprietary runtime component: OpenFreeMap/OSM tiles, DEMNAS BIG, AWS open terrain tiles, standard Web Push/VAPID, SMTP, BMKG/Open-Meteo).
Practices not earned: S1 (no compose), S2 (no migrations, only db.create_all — BORDERLINE-S2-SINGLE), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no Sentry/metrics/tracing).

Flags: none (no proprietary families)
Strength: single MAGMA client module and startup config validation that stops on missing production settings.   Weakness: no compose, migrations, delivery pipeline, dependency bot or monitoring.
Confidence: high   Not verified: actual deploy target (no deploy config in repo; docs mention gunicorn + Caddy).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session: K3 reverted to yes (R13 default mock mode), pending Toni question Q-B.
- Score now: **6** (M: K3; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.

## Update 14 Dec 2026: Toni's answers Q-A/Q-B
- Main session: K3 no under Toni ruling Q-B.
- Score now: **7** (M: -; P: S3,S4).
