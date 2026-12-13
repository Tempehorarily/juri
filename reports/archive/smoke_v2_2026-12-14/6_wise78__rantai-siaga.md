### Magma Mia! (folder 6_wise78__rantai-siaga)
Stack: Python FastAPI + React TS   Aspect: Implementasi
| Kolom | Mistakes | Practices | Skor (5+min(P,5)-M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P1,P2,P3,P5,P7 | 10 | see reports/facts/6_wise78__rantai-siaga.json |

Mistakes: {}
Practices: {"P1": "api/security.py:56-78 RateLimiter, applied in routes_public.py (7) and routes_bpbd.py (4)", "P2": "api/main.py:70-77 security headers + csrf_guard", "P3": "pydantic request models with constraints routes_bpbd.py:101-105", "P5": "tests/ 514 assertions, 70 test files", "P7": "routes_public.py:44 /healthz"}
Notes: P4 not met: no exception handler; P6 not met: no CI; docs/demo mp4 23MB and PDF 14MB are submission material, not I17; gitleaks hit tests/api/conftest.py:28 is a fixture
