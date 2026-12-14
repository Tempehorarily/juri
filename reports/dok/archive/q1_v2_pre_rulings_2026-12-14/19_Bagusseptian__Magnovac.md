### Kang Rongsok (folder 19_Bagusseptian__Magnovac)
Type: git   Parts: backend (FastAPI+SQLite) / frontend (React+Vite, Capacitor APK) / firmware (ESP32, Wokwi) / mosquitto config   Commit: 752dd55 2026-12-13 22:29:38 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6 | Q1,Q3,Q4,Q6,Q7 | 9 | D6: docs/OPEN_SOURCE_LICENSES.md:40-86 has name/version/licence but no source (registry/URL) for any entry. Q1 docs/diagram.png (README.md:26); Q3 README.md:228-241; Q4 README.md:119-142; Q6 README.md:280-287 + 265-274; Q7 README.md:291-297 |

Checked with no mistake: D1 (README.md:1,10,93-101), D2 (README.md:204-224, 191-198, firmware/wokwi/README.md), D3 (.env.example + README.md:206; all config.py defaults), D4 (README.md:249, OPEN_SOURCE_LICENSES.md:12-21), D5 (README.md:281-286 + diagram), D8 (all commands/paths exist), D9 (README.md:70 pip-audit/npm audit results), D10 (versions, ports, /api/health, structure map, Render, "23 write routes", "10 menus" all match), D11 (all relative links resolve, no placeholders). D7 HELD. Q2 no (no own API reference).

Flags: DOC-OUTSIDE-REPO (README.md:4-7,18,154: live app, APK, Wokwi, video attachment; video also in repo), UNLISTED (README.md:222 local default officer login published in docs, value not copied; Node 20+ vs test:logic needing Node 22.6+; README.md:70 cites CI for pip-audit but CI runs only npm audit; component list omits Capacitor packages and LiquidCrystal_I2C)
Strength: Thorough, accurate README with diagram, deploy guide, user tours, test commands and limitations; every checked claim matches the source.   Weakness: Component list lacks a source column (and misses 4 runtime deps).
Confidence: medium (D6 depends on reading "source" strictly; with manifest name accepted as source, coverage 81% and score would be 10)   Not verified: docs/vidio MP4 and external links not opened; Capacitor-generated android deps excluded from count.
