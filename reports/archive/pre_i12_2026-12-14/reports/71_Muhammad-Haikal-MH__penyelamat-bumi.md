### penyelamat bumi (folder 71_Muhammad-Haikal-MH__penyelamat-bumi)
Type: git (shallow)   Parts: backend (FastAPI), frontend (Next.js), ai/ (training scripts), tts/ (optional local Piper), docker/postgres   Stack: Python + TypeScript   Commit: c24e517 2026-12-13 23:32:59 +0700
Aspect: Implementasi   Row: 71 (live 70)   App: https://suarabumi.sikc.my.id/

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I12,I13,I16,I18,I19 | P3,P5,P7 | 2 | see below |

Mistakes:
- I9: README.md is the only doc, and it has no dependency scan result.
- I12: `frontend/src/lib/geoUtils.ts:206` calls Nominatim with fetch and has no timeout or AbortController. The calls to the team's own backend (`services/magma.ts:339`) have none either. All backend httpx calls do set timeouts.
- I13: `frontend/src/lib/geoUtils.ts:225` has `catch { return null }` with no log. Then `FloatingPillNavbar.tsx:195-196` shows "Alamat tidak ditemukan", so a network failure looks like "place not found". This is borderline: geocoding, not disaster data.
- I16: `frontend/src/components/map/SuaraBumiMap.tsx` has about 1320 code lines, over 800. TypeScript is about 66% of the team's own code. `DirectoryPortal.tsx` (~1131) and `UnifiedSidePanel.tsx` (~1101) are also over the limit.
- I18: `backend/magma_service.py:13` hard-codes the MAGMA base URL with no env override. The rule names the MAGMA base URL explicitly.
- I19: `backend/requirements.txt` has only ranges (`>=x,<y`) and the backend has no Python lockfile.

Practices:
- P3: `backend/main.py:181-184` uses Query regex and bounds. `routing/service.py:10-13` and `routing/risk_service.py:31-39` use pydantic models.
- P5: 90 backend test cases with 273 assertion lines, e.g. `tests/test_magma_transport.py` tests the team's own MagmaTransport through httpx.MockTransport. Plus 42 frontend `.test.mjs` cases.
- P7: `backend/main.py:87` has GET `/api/health`. There is no deploy config, so the backend counts as the runnable part.
- Not counted: P1 (no inbound rate limit; the TTS semaphore covers one route only), P2 (no headers), P4 (logging exists but there is no central exception handler), P6 (no CI).

Semgrep ERROR hits were read and none were counted:
- The raw-SQL hits use a constant WHERE clause with bound parameters.
- The innerHTML hits insert only numeric values or constants.
- The XML hits are a stdlib parse of the size-capped MAGMA CAP feed or local offline imports.
- CORS has `allow_credentials=False`.

Flags: NO-HISTORY
Strength: The MAGMA client is solid. It has an endpoint allowlist, one login per hour enforced through the DB, a token encrypted at rest, per-minute and per-day quotas, a cache with a stale flag, and typed 503 errors. Validation and tests are also strong.
Weakness: Large UI component files. Python deps are not pinned. There is no central error handler, CI or security headers. The frontend has a fetch with no timeout and a geocoding catch that hides failures.
UNLISTED: the `lint` script calls eslint, which is not in the deps. Stray `test,txt` files. Dead mock query hooks. `tts/` has no requirements file.
Confidence: medium. A score of 2 sits badly with code quality that is visibly above average. It comes from many small mistakes. I13 (geocoding) and I18 (MAGMA base URL constant) are the borderline calls, and either one would move the score by 1. Worth a juror look.
Not verified: history (shallow clone), the deploy setup (no deploy config in the repo), and whether the tests pass (not run).
