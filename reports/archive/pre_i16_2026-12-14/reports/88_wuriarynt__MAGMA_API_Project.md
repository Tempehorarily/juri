### teman teman (folder 88_wuriarynt__MAGMA_API_Project)
Type: git   Parts: single Streamlit app (UI + offline MAGMA export scripts)   Stack: Python, Streamlit, pandas, Plotly   Commit: 792a78c 2026-12-13 23:59:17 +0700
Aspect: Implementasi (row 88, live row 87)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I2,I8,I9,I18 | none | 1 (5 + 0 - 4) | I2: no `.env.example` in repo, though README.md:26 tells users to copy it (src/config.py:9-10 needs MAGMA_APP_ID/SECRET_KEY). I8: osv, requirements.txt pillow==12.3.0 (runtime) GHSA-332p-7hrc-92wf CRITICAL, GHSA-5x8w-8jj5-q52h CRITICAL + HIGHs. I9: docs/pip-audit.txt is 0 bytes (README.md:35 cites it); no scan result in docs. I18: src/magma_client.py:11 MAGMA BASE_URL hard-coded, no override. |

Not mistakes: I1 (gitleaks 0, creds from env), I12 (timeouts at magma_client.py:27,145), I11/I14 (status codes 401/403/429 handled, scripts catch and stop), I13 (only cache-miss/mtime fallbacks), I15 (src/ services vs tampilan/ UI), I19 (all `==` pins), I20 (run commands resolve). I3/I4 N/A (no admin/upload).
Practices: none (no rate limit, headers, schema validation, logging/central handler, tests, CI or health endpoint; Streamlit Cloud with only a theme config).

Flags: none
Strength: clean MAGMA client (env creds, token reuse, timeouts, explicit 401/403/429 handling) and the live app runs from an archive with visible fetch time, never calling MAGMA at runtime.
Weakness: no maturity practices at all; missing env template and empty dependency-scan file despite README pointing to both; vulnerable pinned pillow.
Confidence: high   Not verified: history (shallow clone); whether Streamlit Cloud adds headers (platform default, not counted); live app not visited.
Unlisted: README refers to missing docs/KOMPONEN.md and has unfilled ISI_* placeholders; leftover PASANG.txt; analysis data duplicated in three folders; src/analysis.py contains UI code.
