### Kang Rongsok (folder 19_Bagusseptian__Magnovac)
Type: git   Parts: BE (FastAPI + SQLite) / FE (React + Vite, Capacitor wrapper) / MQTT broker (compose) / ESP32 firmware   Stack: Python, TypeScript, C++   Commit: 752dd55 2026-12-13 22:29:38 +0700
Aspect: Keberlanjutan (independent double scoring)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1,K3 | S1,S3,S4 | 6 | K1: render.yaml:3-7 (Docker web, plan free, no disk) + config.py:21 default SQLite; records written at main.py:1861-1892 (incident reports), 1968-1993 (officer accounts), 1791 (acks). K3: seed alert database.py:226-246 "Gunung Merapi — Level III (Siaga)", issued_at=now, shown at ObservatoryPages.tsx:2502-2517 with no demo label; fallback defaultLevel volcanoGeo.ts:60-61,198-199 via ObservatoryPages.tsx:899, shown unlabelled at :2740-2756. S1: docker-compose.yml:2-58 (mosquitto, backend with SQLite volume, frontend). S3: main.py:723-736 RuntimeError on default secrets in production, run at startup main.py:753-755. S4: all MAGMA calls in backend/app/sources/magma_v2.py (:387, :532) and backend/app/sources/magma.py (:225). |

Not deducted / not earned: K2 no (SQLAlchemy models models.py:560-753 + create_all), K4 no (CPD dup_pct 0.0), K5 N/A (no proprietary runtime component: Leaflet + OSM, Open-Meteo/met.no, MQTT with configurable host); S2 no (create_all + unversioned ALTER TABLE in database.py:118-144), S5 no (ci.yml only tests/builds, no artefact or deploy), S6 no, S7 no.

Flags: none (no proprietary families).
Strength: one clean MAGMA client folder, compose that starts all server parts, and a production guard that stops the server on default secrets.   Weakness: officer and citizen records live in a SQLite file on a Render free service with no disk, and a seeded "Merapi Level III" alert is presented as a current official MAGMA alert.
Confidence: medium   Not verified: whether the live Render service has a disk configured outside the repo (render.yaml plan free shows none); how often the seed alert is actually within a user's 15 km radius (depends on chosen location).
