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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 9 -> 9.** Mistakes now: I13. Practices now: P1,P2,P3,P4,P5,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Azure VM set up by deploy/setup_vps.sh: :45 copies deploy/systemd/*.service (rantai-api.service ExecStart=/srv/rantai/.venv/bin/rantai-api = backend FastAPI app.api.main:serve; rantai-worker.service = backend worker), :49 installs deploy/Caddyfile (reverse proxy /api/* -> 127.0.0.1:8000, serves frontend/dist). Live parts: backend API + worker (backend/app) and the built frontend behind Caddy.

- I1: no -> no (same). gitleaks: 1 hit backend/tests/api/conftest.py:28 generic-api-key = dummy SMS gateway token in a test fixture (placeholder). scripts/run_local.sh:7 local-only overridable dev passwords for replay mode on localhost (juri-..., admin-...), not the live demo login. README.md:29 says the judge password is only in the submission form, not in the repo. backend seed passwords come from env/random. No real server secret, private key, DB credential or live demo login found in source or docs.
- I13: yes -> yes (same). Catch: frontend/src/routes/BpbdDashboard.tsx:123 apiGet('/api/gladi/scenarios').then(setScenarios).catch(() => undefined) - no log, no error state (unlike refresh at :116 which sets loadError). Reaches user: BpbdDashboard.tsx:83 scenarios default [] rendered at :266-272 as the 'Latihan (Gladi)' section with an empty list, so a failed API call looks like 'no drill scenarios'. Second site: backend/app/domain/terbaru.py:44 except (KeyError, ValueError, TypeError): continue on the latest MAGMA earthquake snapshot (no log) leaves gempa=None, returned by the API and hidden silently at frontend/src/components/TerbaruMagma.tsx:32,40 (card simply not shown). Not counted: PublicHome.tsx:64 desa-zona colours (optional enrichment, map still works; borderline), BpbdDashboard.tsx:104,110 (setDrillId(0)/setRuns([]) fallbacks for UI convenience), targeting.py:65 magnitude parse default.
- P1: yes -> yes (same). backend/app/api/security.py:56-80 RateLimiter + rate_limit dependency raising 429, applied to the general public API of the deployed API: routes_public.py:17,23,32 (public 120/min), :56,61,70 (warga 60/min), routes_petugas.py:36 (ack), routes_sms.py:35 (gateway), routes_bpbd.py:108, plus routes_auth.py:29 login. Inbound, not MAGMA throttling.
- P2: yes -> yes (same). App code of the deployed API: backend/app/api/main.py:70-78 security_headers middleware (nosniff, X-Frame-Options DENY, Referrer-Policy, no-store on /api); security.py:83-95 csrf_guard (custom header + Origin check) applied e.g. routes_auth.py:21, routes_bpbd.py:57,98, routes_gladi.py:38. Deploy config actually used: deploy/Caddyfile:5-13 HSTS/CSP/etc., installed by deploy/setup_vps.sh:49.
- P4: yes -> yes (same). Deployed worker (rantai-worker.service): backend/app/worker/runner.py:74-82 central per-job handler (log.exception + persisted PollJob.last_error/consecutive_failures at :83-91) and :97-100 per-tick handler; logging configured worker/main.py:61. API: logging.basicConfig api/main.py:89, errors raised as HTTPException with consistent {detail} (FastAPI default handler, no custom exception_handler). Counted on the worker's real central handler + logging.
