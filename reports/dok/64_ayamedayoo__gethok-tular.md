### bu ika tolong acc susulan uas kami bu (folder 64_ayamedayoo__gethok-tular)
Type: git   Parts: backend (FastAPI), frontend (React/Vite), iot gateway + Meshtastic nodes, infra (Compose/Caddy/Mosquitto/Valhalla)   Stack: Python 3.12, PostGIS, Valkey, React, Meshtastic   Commit: 4de0120 2026-12-13 23:51:08 +0700
Aspect: Dokumentasi (row 64, live row 63)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 8 (5 + 5 - 2) | D10: backend/README.md:25 "pytest # 68 test" vs 220 test functions in backend/tests (AUDIT_RILIS.md:11: 273); docs/DEMO.md:10 live accounts desa.glagaharjo/posko.kepuharjo not in backend/seed/users_demo.json. D11: docs/DOKUMENTASI.md:27,29,111,414,505 "[PERLU VERIFIKASI/PERLU DATA: ...]" placeholders (also in the PDF). Q1 DOKUMENTASI.md:125-164 mermaid; Q2 backend/README.md:61-65 + docs/contoh-respons/README.md:61-73; Q3 infra/README.md:112-203; Q4 README.md:129-136, screenshots/README.md; Q6 backend/README.md:30-51 + :20-28; Q7 DOKUMENTASI.md:447-448, infra/README.md:286-288 |

No-mistake checks: D1 README.md:18-60; D2 README.md:95-108, frontend/README.md:7-12, iot/README.md:53-57; D3 .env.example covers every setting in backend/app/core/config.py; frontend/.env.example; D4 README.md:64-72 + docs/API_USAGE.md; D5 DOKUMENTASI.md:121-168; D6 docs/DEPENDENCIES.md covers 43/43 direct runtime deps with name/version/source/licence; D8 every documented command/script/path checked and present; D9 docs/SECURITY_SCAN.md:9-12,50,58-61 (pip-audit, npm audit).

Flags: DOC-OUTSIDE-REPO (deployment/demo/video/CI links, README.md:9-12,146-147)
Strength: Very complete doc set: 7-point README, per-part READMEs, full deploy guide, 100%-covered component list, mermaid architecture, API examples, scan results.
Weakness: Stale numbers that contradict the source (backend test count, demo account names) and unresolved "[PERLU VERIFIKASI]" placeholders in the main technical document/PDF.
Confidence: medium   Not verified: whether the backup ESP32 WiFi firmware (iot/node-firmware/kentongan_wifi, no flash steps in docs) is a required runtime part. Treated as an optional fallback, so D2 = no; if it counts, the score is 7. docs/PRD.md (plan) and docs/AUDIT_RILIS.md (audit snapshot) were not checked for D10/D11.
