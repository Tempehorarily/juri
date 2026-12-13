### Magma Mia! (folder 6_wise78__rantai-siaga)
Type: git   Parts: backend (Python/FastAPI + worker), frontend (React/Vite/TS PWA)   Stack: python, node   Commit: af75786 2026-12-13 12:27:01 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I7 | P1,P2,P3,P4,P5,P7 (6, capped 5) | 9 | I7: frontend/src/components/DesaMap.tsx:6,158,194 (the browser loads MAGMA WMS tiles and legend directly from the MAGMA host; public endpoint, no credentials). P1: api/security.py:147-171, routes_auth.py:29. P2: api/main.py:70-78, security.py:174-186. P3: routes_auth.py:24-26, routes_bpbd.py:101-105. P4: worker/runner.py:74-100. P5: 216 pytest cases / 514 asserts, 47 vitest / 109 expect. P7: routes_public.py:113 /healthz |

Calculation: M=1, P=6 (capped at 5), so 5 + 5 - 1 = 9.

Flags: CRITICAL-SECURITY (I7: the browser calls MAGMA's public WMS directly; no secret or token exposed, low severity, juror to confirm)
Strength: A clean layered backend (routes, domain, MAGMA client, worker). The MAGMA client has timeouts, a persisted login guard, quotas and Retry-After handling. Pydantic validation, rate limiting, CSRF checks and security headers are all wired in. 260+ real tests.
Weakness: Map overlays fetch MAGMA WMS from the browser with a hard-coded MAGMA URL (DesaMap.tsx:6), which goes against "server-side only". There is no CI.
Confidence: medium (I7 is a judgement call. If the juror decides public WMS map tiles are exempt, the score becomes 10.)
Not verified: git history (shallow clone, NO-HISTORY for secret history); the 69-page docs PDF was not read (I9 already met by docs/SECURITY.md); runtime behaviour.
Unlisted: stray frontend/frontend/public/ icon duplicates; terbaru.py:44,57,70 skip malformed snapshots without logging; frontend fetch has no timeout; no custom FastAPI exception handler.


**Ruling 14 Dec:** public MAGMA WMS tiles in the client are not I7 (CRITICAL-SECURITY flag for that removed). Mistakes none; practices P1,P2,P3,P4,P5,P7. **Score 10** (was 9).


**Strict I13 re-check 14 Dec:** frontend/src/routes/BpbdDashboard.tsx:123 and PublicHome.tsx:64 apiGet(...).catch(() => undefined) discard API errors silently (strict ruling 14 Dec). Mistakes I13. **Score 9** (was 10).
