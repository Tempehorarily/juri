### innamal a'malu binniyati (folder 62_RusdiansyahAlief19__pulih-hackathon)
Type: git   Parts: FastAPI web (fullstack, Jinja2 + static JS) + worker   Stack: Python 3.12, FastAPI, SQLAlchemy, Postgres   Commit: c8655ad 2026-12-13 19:58:27 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S1,S3,S6 | 8 | S1 docker-compose.yml:1-113 (web, worker, db postgres:16 + volume, caddy); S3 app/config.py:91-128 validator run at startup via app/db.py:17 / app/main.py:49; S6 .github/dependabot.yml:3-5 (pip) |

Mistakes checked: K1 no (data in Postgres via SQLAlchemy, app/models.py; module dicts are caches only); K2 no (ORM models + create_all, app/db.py:28); K3 no (fixture levels only in labelled "Mode contoh", base.html:83; production forces live, config.py:108); K4 no (CPD dup_pct 0.0); K5 no (Esri tiles pusat-kendali.js:29 have OSM alternative in the base-map switcher, pusat-kendali.js:34).
Practices not earned: S2 (no migrations; create_all + one ALTER at start, app/db.py:21-32), S4 (scripts/cek_magma.py:70 calls MAGMA directly outside app/magma/client.py), S5 (CI only lint/test/security scans), S7 (no metrics/tracing/error tracking).

Flags: PROPRIETARY (Esri/ArcGIS tiles, not counted: OSM alternative wired)
Notes for re-check: BORDERLINE-S4-SCRIPT (only outside MAGMA call is the hand-run scripts/cek_magma.py; if excluded S4 = yes, score 9); BORDERLINE-S4-ASSET (server-side KRB WMS tile proxy app/web/pusat_kendali.py:112, ignored as WMS tile); BORDERLINE-S2-SINGLE (schema run at start, no versioned migrations).
Strength: full compose stack (web, worker, Postgres with volume, Caddy) with production config validation that refuses to start on missing settings, and Dependabot.
Weakness: no versioned migrations (create_all + ad-hoc ALTER), no build/deploy pipeline, no error tracking.
Confidence: high   Not verified: runtime behaviour (static review only); whether Render deploy is actually used versus the compose/systemd stack.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **9** (M: -; P: S1,S3,S4,S6). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
