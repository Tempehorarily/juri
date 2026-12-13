### Be Prepared (folder 67_AnakBaru1__MagmaTalk)
Type: git   Parts: backend (FastAPI/Python), frontend (React+Vite PWA, Vercel)   Stack: python, node   Commit: 8eba664 2026-12-13 22:47:42 +0700
Aspect: Implementasi (row 67, live row 66)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I8,I9,I13,I16,I19 | P1,P2,P3,P7 | 3 | see below |

Mistakes:
- I1: admin email + non-placeholder password hard-coded as default in `backend/app/core/config.py:81-82`, repeated as fallback in `backend/app/services/audit.py:50-51`; `ensure_initial_admin` (run at startup, `main.py:38`) upserts an active admin with it. Same value in `.env.example:120-121` (other template values are `dummy_*`). Value redacted (Siag***). gitleaks hit `seed_demo.py:238` is a false positive.
- I8: osv: maplibre-gl 4.7.1 GHSA-jrc7-96c5-q579 CRITICAL, runtime dependency (`frontend/package.json`).
- I9: no dependency scan result in docs (`docs/SRS_dan_Alur_Sistem.md:70` only plans it).
- I13: `magma_client.py:253-262` swallows timestamp parse errors with no log and returns `datetime.now()`; used as event `issued_at` (`:753, :1202, :1497`), shown as "Terbit ..." in `EventDetailDrawer.tsx:390`. Missing/bad MAGMA times look like current events.
- I16: `backend/app/services/magma_client.py` 2339 lines (~2100 code lines), Python ~47% of own code.
- I19: `backend/requirements.txt` only `>=,<` ranges, no Python lockfile.

Practices:
- P1: SlowAPI `@limiter.limit(PUBLIC_API_RATE_LIMIT)` on general routes (`reports.py:133,180`, `geohazard.py:78,108,157`, `closures.py:84`, `routing.py:25`, `aid.py:206`); limiter registered `main.py:73-74`. No backend deploy config in repo, so the runnable backend counts.
- P2: `reports.py:727-731` sets nosniff + CSP on the public photo response (single route only; juror check).
- P3: pydantic `PublicReportCreate` in `reports.py:210`, Query bounds `reports.py:141`, `schemas/auth.py:11-12`.
- P7: `main.py:90` `/health`, `api/v1/health.py:15` with DB check.
- Not met: P4 (only a RateLimitExceeded handler, `main.py:74`; no central handler), P5 (3 script-style integration checks with ~139 asserts, incl. `test_stage3.py` against the own app via ASGITransport, but 0 framework test cases: borderline), P6 (no CI).

Unlisted: browser `fetch` to own backend has no timeout (`api.ts:222`); CORS regex `https://.*\.vercel\.app` with credentials (`main.py:84`); dummy JWT_SECRET/IP salt defaults, APP_DEBUG default True; admin password reset on every startup (`audit.py:86-89`).

Flags: CRITICAL-SECURITY (I1, default admin password), PROPRIETARY (Gemini default AI provider `config.py:189`, alternatives Ollama/OpenAI-compatible; Esri basemap fallback `mapVisuals.ts:89`)
Strength: Clean layered FastAPI backend: MAGMA server-side only, timeouts on all outbound calls, stale-cache fallback, RBAC on admin/upload, magic-byte upload checks, rate limiting.
Weakness: Hard-coded default admin password, no backend lockfile, critical maplibre-gl vuln, a 2300-line MAGMA client, no real test suite or CI.
Confidence: medium   Not verified: whether the live backend overrides ADMIN_PASSWORD; whether P5 script-style tests should count; I13 rests on a timestamp fallback, not a fetch failure; history (shallow clone).


## Juror assistant correction (14 Dec 2026)
P2 changed from yes to no: headers are set only on the single photo route (backend/app/api/v1/reports.py:727-731), with no global header middleware; a single-route header is not P2 (same as rows 45 and 48). **Nilai Implementasi: 3 -> 2.**
