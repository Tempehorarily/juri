### Magma Mia! (folder 6_wise78__rantai-siaga)
Type: git   Parts: BE API + worker (Python/FastAPI, SQLite), FE (React/Vite PWA), self-hosted ntfy   Stack: Python 3.12, FastAPI, SQLModel, React 19, Leaflet   Commit: af75786 2026-12-13 12:27:01 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 | S3 backend/app/api/main.py:53-59 (RuntimeError on missing JWT_SECRET in live mode, in uvicorn factory main.py:90); S4 backend/app/magma/client.py:101 (single MagmaClient, wms.py:42 and scripts/record_snapshots.py:39 use it; no other own MAGMA caller) |

Checked, no mistake: K1 no (SQLite at var/rantai.db on a VPS, persistent path deploy/systemd/rantai-api.service:15, setup_vps.sh:32,55; in-memory dicts are rate-limit/lockout only); K2 no (SQLModel tables backend/app/models.py:9-234, create_all db.py:21); K3 no (level literals only in glossary/cards reference data; replay mode carries a "Mode rekaman ... bukan status terkini" banner, PublicHome.tsx:82-85); K4 no (CPD dup_pct 0.0); K5 N/A (no proprietary runtime component: OSM tiles, public MAGMA WMS, self-hosted ntfy, BMKG feed; Azure VM is hosting only).
Practices not met: S1 (no compose, systemd units), S2 (no migrations, create_all), S5 (no CI), S6 (no dependabot/renovate), S7 (no metrics/tracing/error tracking).

Flags: NO-HISTORY (shallow clone). PROPRIETARY: none (Azure VM hosting not counted).
Strength: one MAGMA client with quota/token state, persistent SQLite on VPS with daily backup, no duplication.   Weakness: no versioned migrations, no CI build/deploy, no dependency bot, no monitoring.
Confidence: medium (S3 is borderline: one required secret, checked only in live mode)   Not verified: runtime behaviour; docs PDF not read.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
