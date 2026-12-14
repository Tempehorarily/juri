### Innama Syududu (folder 30_NullExtra__Project-Magma)
Type: git   Parts: BE (FastAPI + SQLite), FE (React/Vite PWA + Leaflet)   Stack: Python, JavaScript   Commit: c950c70 2026-12-13 17:37:51 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1 | - | 4 | K1: backend/app/modules/family_forum/service.py:335 (forum_posts INSERT into SQLite file, config.py:29 / :63 /tmp on Vercel); targets render.yaml:5 free plan no disk, vercel.json:3-4 serverless, Dockerfile:22 no volume |

Checked, not deducted: K2 no (database.py:41-72 CREATE TABLE), K3 no (landing status live, volcano_status_service.js:76; example pack labelled "Contoh"), K4 no (CPD dup_pct 0.0), K5 N/A (no proprietary runtime component).
Practices all no: no compose (S1), no migrations (S2), settings all defaulted / credential check at request time token_vault.py:200 (S3), MAGMA login in core/token_vault.py:202 apart from modules/magma/service.py (S4, borderline), no CI (S5), no Dependabot/Renovate (S6), no monitoring (S7).

Flags: none (no proprietary families; Firebase only as Hosting)
Strength: Clean modular backend with a single fetch_magma_resource entry used by every feature module, zero code duplication, open-data stack only.
Weakness: Family forum reports live in a SQLite file on hosts with no persistent disk; no CI, migrations, dependency bot or startup config check.
Confidence: medium   Not verified: S4 borderline (token_vault.py used only by the magma module; strict one-file/one-folder reading applied, would give 5 if accepted); DATA_MODE on Vercel not in repo; one JS file skipped by CPD lexer.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, S4:no>yes, K3:no>yes.
- Score now: **5** (M: K1,K3; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
