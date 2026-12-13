### Magma Mia! (folder 6_wise78__rantai-siaga)
Type: git   Parts: BE (FastAPI API + worker) / FE (React+Vite PWA)   Stack: Python 3.12, TypeScript   Commit: af75786 2026-12-13 12:27:01 +0700
Aspect: Implementasi (double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13 | P1,P2,P3,P4,P5,P7 | 9 (5 + 5 - 1) | I13: frontend/src/routes/PetugasAdmin.tsx:76 `.catch(() => setRows([]))` on GET /api/bpbd/petugas, then :232-233 shows "Belum ada petugas terdaftar" as if real. P1: api/security.py:56-80 rate_limit on routes_public.py:17-70, routes_petugas.py:36, routes_sms.py:35, routes_bpbd.py:108 (deployed via deploy/systemd/rantai-api.service). P2: deploy/Caddyfile:5-13 (installed by deploy/setup_vps.sh:49) + api/main.py:70-78 + csrf_guard security.py:83-95. P3: pydantic models in all route files. P4: logging api/main.py:89, worker/main.py:61; central handler worker/runner.py:80-82,99-100. P5: 216 pytest cases / 514 asserts + 47 vitest cases. P7: routes_public.py:44 /healthz. |

Flags: none
Strength: Clean layering (routes / domain / magma client / worker), careful MAGMA client (persisted login guard, quota, Retry-After, timeouts, secret redaction), strong auth/CSRF/rate limits, and a large real test suite.
Weakness: No CI. One admin list fetch hides its failure as an empty list. The API has no custom global exception handler (it relies on FastAPI HTTPException).
Confidence: medium (P4 is borderline: the central handler is in the worker loop, not an API exception handler; without P4, P is still 5 and the score stays 9).
Not verified: runtime behaviour, the live deploy actually matches deploy/ (static review only), and the uv.lock vs pyproject sync. The PDF manual was read as text via ghostscript (no password found). The OSV DB date is as pinned.
UNLISTED: stray frontend/frontend/public/ duplicate icons; in-memory per-process rate limiter; best-effort silent catches at BpbdDashboard.tsx:110,123, PublicHome.tsx:64, PetugasAdmin.tsx:88.
