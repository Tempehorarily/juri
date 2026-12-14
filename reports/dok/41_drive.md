### KRAKATAU (folder 41_drive)
Type: drive/zip   Parts: web-app (static HTML + Leaflet), ml (offline Python pipeline)   Stack: HTML/JS, Leaflet 1.9.4, Python (pandas, sklearn, xgboost)   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9,D10 | Q6,Q7 | 4 | D6: README.md:19 pip package names only, no version/source/licence, Leaflet not listed. D9: README.md (only doc) has no scan result. D10: README.md:13 "161 faults" vs web-app/data/eq.json flt = 177 fault polylines (prep.py:53, template.html:285). Q6: README.md:8-18 structure map + README.md:11-12 edit template.html/id.json then python build.py. Q7: README.md:21-26 Data and limits. |

D1, D2, D5, D8, D11 no; D3 N/A (no config read); D4 N/A (no MAGMA call in code; snapshot from local CSV export, volrep.py:3); D7 HELD; Q5 DROPPED.
Flags: DOC-OUTSIDE-REPO (README.md:6 live app link), NO-HISTORY
Strength: Short but accurate README; every command and file it names exists, and limits of the data are stated honestly.
Weakness: Single 26-line README: no component list, no scan result, no diagram, usage or deploy guide; one wrong fault count.
Confidence: medium   Not verified: D10 rests on one data count (161 vs 177); Q6 developer note is borderline (edit template + rebuild note).
