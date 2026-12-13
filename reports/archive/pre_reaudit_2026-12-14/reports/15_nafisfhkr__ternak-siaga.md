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
