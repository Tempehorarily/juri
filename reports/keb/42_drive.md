### K Boy (folder 42_drive)
Type: drive/zip   Parts: FastAPI backend + ingest worker + Telegram bot (Python, SQLite) / React-Vite PWA frontend   Stack: Python 3.12 FastAPI, SQLite, React 19, MapLibre   Commit: drive/zip
Aspect: Keberlanjutan dan potensi pengembangan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3 | 6 | S3: backend/telegram_bot.py:410-412 (bot stops with message on missing TELEGRAM_BOT_TOKEN/EXA_API_KEY/NARA_API_KEY), telegram_bot.py:39-40 |

Mistakes checked:
- K1 no: user data in SQLite (backend/app/db.py:195-235, storage.py:50) on a VPS with persistent disk (deploy/systemd/siaga-api.service:17, deploy/deploy.sh:15).
- K2 no: schema in backend/app/db.py:12-235 and storage.py:53-104.
- K3 no: no volcano level/status literals; levels come from MAGMA via SQLite.
- K4 no: CPD `files=87 measured_lines=10240 duplications=0 dup_pct=0.0`.
- K5 no: Telegram Bot API, Exa, NaraRouter are all optional in code (telegram_bot.py:410-412 + deploy.sh:23 does not enable the bot; app/routes/answer.py:67-68,102-105 returns 503 without keys). Basemap is OpenFreeMap (Peta.tsx:12).

Practices not earned: S1 (no compose; systemd units), S2 (one CREATE TABLE IF NOT EXISTS script at start, BORDERLINE-S2-SINGLE), S4 (two MAGMA clients: app/magma/client.py and backend/magma_api.py:16,58,122), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no metrics/tracing/error tracking).

Flags: PROPRIETARY (Telegram Bot API, Exa search API, NaraRouter LLM API; 0 counted)
Strength: Clean, duplication-free code, data in a persistent SQLite DB with a full schema; proprietary AI/bot services cleanly optional.
Weakness: Two parallel MAGMA clients (async httpx client and a urllib client used by the worker); no migrations, CI, dependency bot or monitoring.
Confidence: medium   Not verified: whether the deployed instance runs the bot; S3 rests on the bot part's startup check (FastAPI settings have defaults only); run.py launcher requires the AI/Telegram keys, which weakens the K5 "optional" reading for local runs.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S3). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
