### K Boy (folder 42_drive)
Type: drive/zip   Parts: backend (FastAPI + worker), frontend (React/Vite PWA), Telegram bot, run.py launcher   Stack: Python 3.12/uv, Node/npm, SQLite   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q1,Q2,Q4,Q6 | 7 | D10: docs/ARSITEKTUR.md:70 GET /api/radar vs routes/data.py:30 POST; ARSITEKTUR.md:75-78 /api/push/* and /api/telegram/webhook exist in no router (main.py:97); ARSITEKTUR.md:81 "no admin endpoint" vs routes/account.py:267-303; ARSITEKTUR.md:41 API limiter 10/min vs config.py:31 120; docs/PENGGUNAAN-AI.md:17 "80 tes" vs 7 test methods. D11: docs/PENGGUNAAN-AI.md:16 refers to backend/tests/fixtures/, which is not there. Q1 README.md:49-56 mermaid + ARSITEKTUR.md:3-12; Q2 ARSITEKTUR.md:66-79; Q4 Manual Book CekMagma.docx (step lists + Gambar 1-40); Q6 README.md:127-142 + :105-112 |

No mistake on D1-D6, D8, D9: README.md covers the problem, features, mermaid flow, install/run (uv sync, npm ci/build, run.py) and an env table; docs/KOMPONEN-LISENSI.md lists all 14 direct runtime deps with version, PyPI/npm URL and licence (100%); docs/AUDIT.md gives pip-audit and npm audit results. Every documented command/path exists; ports 5180/8000 match.

Flags: DOC-OUTSIDE-REPO (README.md:69,75 and REFERENSI.md external links, not followed)
UNLISTED: .env.example:1 "folder V2" typo; REFERENSI.md is mostly a copy of the rules/MAGMA reference (not checked); README.md:96-97 says EXA/NARA keys only for the assistant, but run.py:59-63 requires them to start.
Strength: complete content set (component list at 100%, scan results, architecture, illustrated manual book).   Weakness: the endpoint table and limiter/stale figures in ARSITEKTUR.md do not match the code (push/webhook routes missing, admin routes denied).
Confidence: high   Not verified: Drive-level ManualBook-siagalapis.pdf (outside the scan dir; the in-repo .docx was read instead); Q3 refused because deploy steps exist only as comments in deploy/deploy.sh.
