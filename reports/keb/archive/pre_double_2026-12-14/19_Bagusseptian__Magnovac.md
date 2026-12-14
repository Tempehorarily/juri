### Kang Rongsok (folder 19_Bagusseptian__Magnovac)
Type: git   Parts: BE (FastAPI) / FE (React+Vite) / Android (Capacitor) / Mosquitto / ESP32 firmware   Stack: Python, TypeScript, C++   Commit: 752dd55 2026-12-13 22:29:38 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1,K3 | S1,S3,S4 | 6 | K1: incident reports/officers/alerts/acks/tasks in SQLite (main.py:1871, 1981, 1711, 1791, 2142; config.py:21) on Render free with no disk (render.yaml:3-8); README.md:241 says DB resets on restart. K3: seed alert Merapi "Level III (Siaga)", mode LIVE, issued_at=now (database.py:226-251), shown as active Smart Alert labelled MAGMA/PVMBG (ObservatoryPages.tsx:1098-1120, EmergencyAlertOverlay.tsx:90-91), never closed by a fetch. S1: docker-compose.yml mosquitto+backend(+SQLite volume)+frontend. S3: main.py:723-736 RuntimeError on default secrets in production, run at main.py:755. S4: all MAGMA calls in backend/app/sources/ (magma_v2.py, magma.py). |

K2 no (SQLAlchemy models + create_all, database.py:116). K4 no (CPD dup_pct=0.0). K5 no (HiveMQ public broker cleared: configurable MQTT host config.py:40 + Mosquitto in compose). S2 no (no migrations), S5 no (CI builds but no artefact/deploy), S6 no, S7 no.

Flags: PROPRIETARY (HiveMQ public broker, not counted)
Strength: Full compose stack with own MQTT broker; MAGMA access kept in one sources layer; startup guard against default secrets.   Weakness: Live deploy keeps all operator data in SQLite on an ephemeral Render free disk; a hard-coded Level III seed alert is re-issued on each restart.
Confidence: medium   Not verified: who sees the seed alert in practice (only users within 15 km of Merapi; default preset is about 16 km away); S4 depends on reading "one folder" to cover two MAGMA client files.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: K1,K3; P: S1,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
