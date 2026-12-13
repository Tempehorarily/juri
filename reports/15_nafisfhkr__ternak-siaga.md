### yang penting makan (folder 15_nafisfhkr__ternak-siaga)
Type: git   Parts: FE (Next.js/TS) + BE (FastAPI/Python, PostgreSQL)   Stack: Next.js 15, React 19, Leaflet; FastAPI, SQLAlchemy, Alembic, OR-Tools, httpx   Commit: 9a7c887 2026-12-13 19:14:59 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I18,I19 | P1,P3,P5,P6,P7 | 7 | I8: osv postcss 8.4.31 HIGH (GHSA-6g55-p6wh-862q, GHSA-r28c-9q8g-f849) at frontend/package-lock.json:1632 (next/node_modules/postcss, runtime transitive). I18: backend/app/services/magma_transport.py:19 MAGMA host constant, no override (a deliberate allowlist). I19: backend/requirements.txt has ranges only and no Python lockfile (docs/COMPLIANCE_AND_LICENSES.md:31). P1: rate_limiter.py:70-116 wired in routers/auth.py:206-217. P3: schemas.py Field bounds + contracts.py:18 extra=forbid. P5: 97 tests, 376 asserts in backend/tests. P6: .github/workflows/ci.yml ruff+pytest+typecheck. P7: main.py:95 /health. |

Flags: none
Strength: A clean service layer with an allowlisted MAGMA transport (timeout, pacing, token reuse with a 1/hour login reservation, shape checks), strict pydantic validation, and real tests run in CI.
Weakness: No Python lockfile (ranges only). The vulnerable postcss nested under next is documented but not fixed. There is no logging (so no P4) and there are no security headers (so no P2).
Unlisted: MAGMA app_id/secret_key sent as query params on POST (token_manager.py:298-302 -> magma_transport.py:90). Frontend fetch has no timeout (api.ts:113). IndexError possible on an empty `data` list (magma_adapter.py:85).
Confidence: medium   Not verified: whether the MAGMA docs require query-param login; I18 depends on reading the hard-coded MAGMA host constant as "MAGMA base URL" (it is a deliberate security allowlist); I12 not applied to the browser fetch to the team's own backend.


**Rulings 14 Dec:** P1 needs general API limit; P2 needs live config; allowlist host is not I18. Mistakes I8,I19; practices P3,P5,P6,P7. **Score 7** (was 7).


**Strict I13 re-check 14 Dec:** frontend/src/app/rencana/page.tsx:93-94 listVehicles/listShelters .catch(() => null) discard API errors silently (strict ruling 14 Dec). Mistakes I8,I13,I19. **Score 6** (was 7).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 6 -> 7.** Mistakes now: I8,I19. Practices now: P3,P5,P6,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Backend (FastAPI) on Railway from backend/Dockerfile (README.md:70-72 'Backend dijalankan dari backend/Dockerfile'; Dockerfile CMD uvicorn app.main:app); frontend (Next.js) on Vercel (README.md:87-89), no vercel.json. P1/P2/P4 checked in backend/app and frontend/next.config.ts.

- I1: no -> no (same). gitleaks only hit backend/tests/test_auth.py:94 (generic-api-key: wrong-secret test fixture 'othe...'). .env.example values empty. docs/API_CONTRACT.md:134 uses placeholder '<demo-password>'. README.md:66 says seed passwords come from env SEED_*_PASSWORD. No hard-coded login in frontend/src (grep password/pin: only form state and types).
- I13: yes -> no (changed). frontend/src/app/rencana/page.tsx:93-94 listVehicles/listShelters .catch(() => null): optional enrichment only. Plans list still comes from listPlans (errors go to setError, page.tsx:110-111). Missing vehicles/shelters only set maxCapacity=null (PlanDetailPanel.tsx:162,201), so the capacity is hidden, not faked (PlanDetailPanel.tsx:660-662,728-730 show ' ekor' without '/ cap', progress bar omitted). frontend/src/app/page.tsx:104,112 are video.play() (UI, not data). EvacuationMapClient.tsx:103 is a UI GeoJSON render. lib/api.ts:153 re-throws as ApiClientError; api.ts:169 is JSON-parse fallback before throwing. Backend: location_awareness.py:114-115 returns _unknown(...) with an explicit failure message (visible UNKNOWN state); extractor.py:416,478, token_manager.py:59, planning_integration.py:42 are input-parse validation returning None/[] on malformed values, not hidden upstream failures.
- P1: no -> no (same). Only LoginRateLimiter (backend/app/services/rate_limiter.py:43) used in routers/auth.py:39-40 and routers/peternak.py:57-58 (login only). plans.py:247 429 SOLVER_BUSY is a concurrency guard, not a rate limit. No middleware limiter in main.py.
- P2: no -> no (same). backend/app/main.py:82-83 sets only Cache-Control no-store; no CSP/X-Frame-Options/HSTS/nosniff or CSRF anywhere (grep backend, frontend/src). frontend/next.config.ts is empty ({}), no vercel.json.
- P4: no -> no (same). Central handlers exist (backend/app/main.py:35-67, consistent error envelope), but no logging in backend/app: grep logging/getLogger/logger finds nothing; only print is seed.py:357 (seeder CLI). Exception handler main.py:65-67 discards the exception without logging.


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. frontend/src/components/InventoryBentoSection.tsx has 1100 code lines and TypeScript is 62% of own code, so I16 = yes. **Nilai Implementasi: 7 -> 6.**
