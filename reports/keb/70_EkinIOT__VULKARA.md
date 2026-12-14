### PlsJuara (folder 70_EkinIOT__VULKARA)
Type: git   Parts: BE (FastAPI, serves static web)   Stack: Python FastAPI + SQLAlchemy, vanilla HTML/JS   Commit: 7a31cf4 2026-12-10 20:08:50 +0700
Aspect: Keberlanjutan dan potensi pengembangan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S3 | 6 | S3: backend/app/config.py:78-80 (APP_SECRET_KEY required outside dev, RuntimeError), config.py:86-92, run at startup backend/app/main.py:49. K1 no: data in SQLAlchemy DB via DATABASE_URL (config.py:94-98), target unknown. K2 no: ORM models backend/app/models.py:47-184 + create_all main.py:51. K3 no: fictional fixture labelled SIMULASI (web/js/layout.js:65-70, config.py:85-92). K4 no: dup_pct=0.0. K5 N/A: no proprietary component. |

Flags: none (no proprietary component; PROPRIETARY not raised)
Strength: Clean config loader that fails fast on missing secret / unsafe mock mode; no duplication; ORM schema for all tables.
Weakness: No compose, migrations, CI, dependency bot or monitoring; live MAGMA client not implemented (UNLISTED), so no MAGMA client module to earn S4.
Confidence: high   Not verified: deploy target (no deploy config in repo); BORDERLINE-S2-SINGLE (schema only via create_all at startup).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S3). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
