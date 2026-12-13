### Voyage (folder 73_MohammadIzza__simpul)
Type: git   Parts: BE (FastAPI) + FE (static MapLibre via nginx) + offline ETL   Stack: Python, PostGIS, JS, nginx, Docker Compose   Commit: 2391b71 2026-12-13 23:28:44 +0700
Aspect: Implementasi (row 73, live row 72)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I19,I20 | P2,P3,P4,P5,P6,P7 | 5 + 5 - 3 = 7 | I9: no dependency scan in README/docs. I19: api/requirements.txt:1-8 mostly unpinned, no lockfile. I20: README.md:548 `docker compose run --rm api pytest -q` but pytest not installed (api/requirements.txt, api/Dockerfile:12). P2: web/nginx.conf:67 CSP, mounted docker-compose.yml:79, deployed by deploy/auto-deploy.sh:46. P3: routers/analisis.py:266 pydantic + Query bounds. P4: main.py:21-29 logging + main.py:64-76 central handlers. P5: 31 cases / 83 assertions (api/tests). P6: .github/workflows/ci.yml:31-33. P7: routers/umum.py:31 /api/health. |

Flags: none
Strength: Clean layered FastAPI backend; MAGMA only server-side with endpoint allowlist, 3 s gate, token reuse, timeouts, stale-cache marking; real tests in CI; frontend escapes all HTML.
Weakness: Unpinned runtime dependencies with no lockfile, no dependency scan in docs, README test command uses pytest that the image does not have; admin token falls back to a known default (UNLISTED).
Confidence: medium   Not verified: I8 borderline — the only CRITICAL osv hit (certifi GHSA-6q48-6c7w-9gw2) comes from etl/requirements.txt, treated as offline tooling (README says ETL is not part of runtime); if the juror counts ETL as runtime, I8 = yes and score = 6. Live deploy env (whether ADMIN_TOKEN is set) not checkable. History not verifiable (shallow clone).
