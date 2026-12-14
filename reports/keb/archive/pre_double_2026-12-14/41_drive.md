### KRAKATAU (folder 41_drive)
Type: drive/zip   Parts: static web app (web-app/), offline ML/data scripts (ml/)   Stack: HTML/JS + vendored Leaflet 1.9.4, Python (pandas, sklearn, xgboost)   Commit: drive/zip
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | - | 5 | K1 N/A (no user data, static site, template.html:345); K2 N/A (no database); K3 no: volcano levels in data/eq.json are a labelled dated snapshot (template.html:209 "latest data {0}, not live", :287 report date in tooltip, :194 report date + "Older report"); K4 no: dup_pct=0.0; K5 N/A: no proprietary component (no tile layer, only local GeoJSON, template.html:350-353). S1-S7 none: no server part, no DB, no CI, no dependency bot, no monitoring, no MAGMA API call (data from an offline MAGMA CSV export, volrep.py:3). |

Flags: none (no proprietary families)
Strength: Fully static, self-contained app with no proprietary runtime dependency; volcano status is clearly labelled as a dated, not-live snapshot.
Weakness: No delivery or maintenance machinery (no CI, no dependency updates, no live MAGMA client); data refresh needs a manual rerun of scripts that depend on upstream files not included (prep.py:2, volrep.py:3).
Confidence: high   Not verified: actual GitHub Pages deployment (no config in source); upstream data files for prep.py/volrep.py are not included.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **5** (M: -; P: -). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
