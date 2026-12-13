### KRAKATAU (folder 41_drive)
Type: zip (Drive)   Parts: static web app (web-app/) + offline Python ML/data-prep scripts (ml/)   Stack: HTML/JS + vendored Leaflet 1.9.4; Python (pandas, scikit-learn, xgboost)   Commit: drive/zip
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I15,I18,I19 | - | 1 (5 + 0 - 4) | I9: README.md, the only doc, has no dependency scan result. I15: template.html:136-167 has the geo/priority logic (nearCell, qStats, areaHTML) inline with HTML building and event wiring, with no data/service module. I18: hard-coded absolute paths with no override in prep.py:2, volrep.py:3, build_kab.py:9, kabmatch.py:5, add_points.py:8 (/home/claude/work/...) and add_infra.py:5 (/mnt/user-data/uploads). I19: the Python part has no requirements/lock file, and README.md:19 gives an unpinned `pip install`. |

Checked and not counted: I1 (gitleaks 0), I7 (client fetches only the local data/*.json at template.html:345, and the MAGMA data is an offline snapshot), I10 (semgrep hits only in vendored leaflet.js), I13 (the empty catches at template.html:119/327 only guard the localStorage language setting; cek_risiko.py:85 falls through and then raises; cek_risiko.py:167 is plt.show only), I16 (largest own file is template.html at 356 lines; index.html is generated), I20 (build.py and seismo_ml.py exist and their imports resolve). I2/I3/I4/I12 N/A: there is no server, no config and no external calls.
Practices: none (no own API, headers, schemas, logger or error handler, tests, CI or health endpoint).

Flags: NO-HISTORY
UNLISTED: the generated index.html is committed next to its template.html; the script that built eq.json `cells`/`kabs`/`att` is missing, and prep.py/volrep.py need upstream files that are not included, so the data cannot be rebuilt from the source; build_kab.py:19 loads a pickle from /tmp; the Python scripts are dense flat one-liners; place names go into innerHTML unescaped (bundled own data, low risk).
Strength: a clean, self-contained static app that labels MAGMA data as a dated, not-live snapshot and escapes report text. The ML script uses honest spatial-block validation.
Weakness: the data pipeline is not reproducible (absolute sandbox paths, missing producer script, unpinned dependencies), and there are no tests, CI or docs on dependency scanning.
Confidence: medium (I15 is a judgement call for a single-file static app)   Not verified: the final host behind the bit.ly APP_URL (not visited); git history (zip).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 1 -> 1.** Mistakes now: I9,I15,I18,I19. Practices now: none. Flags: NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: geo-guard-source/web-app static site (index.html built by build.py), hosted on GitHub Pages per README.md:6 'Live app: https://geo-guard.github.io/geo-guard/'; no deploy config file and no server part. ml/ is offline scripts, not served.

- I1: no -> no (same). reports/tool_output/41_drive/gitleaks.json is [] (0 hits); README.md read in full: no demo login; grep for password/secret/token/api key/email in own .py/.html/.md: no hits outside vendored leaflet.js; app has no login
- I13: no -> no (same). template.html:119 and :327 localStorage language pref read/write (best-effort UI side work, falls back to 'en'); cek_risiko.py:85 ValueError on 'a,b' parse falls through to city/province lookup and raises ValueError at :88 if unknown (not hidden); cek_risiko.py:167 plt.show() display failure after the figure is already saved at :166 (side work). Data load failure is shown: template.html:355 .catch inserts 'Could not load data.' message. index.html:780/988 are generated copies of template.html:119/327.
- P1: no -> no (same). deployed part is a static GitHub Pages site; no own inbound API exists, so no rate limiting
- P2: no -> no (same). no server code and no used deploy config setting headers; template.html head has no CSP meta; GitHub Pages defaults only
- P4: no -> no (same). static client only; no logger and no central error handler (only a single data-load .catch at template.html:355)


## I12 strict re-audit (14 Dec 2026)
I12 changed N/A -> no: No external outbound HTTP call in team code: web-app/template.html:345 (and generated index.html:1006) fetch same-origin static data/eq.json and data/provinces.json; Python scripts in web-app/ (build.py, prep.py, volrep.py) and ml/ make no HTTP calls; Leaflet loads tiles itself.
**Nilai Implementasi: 1 -> 1.**
