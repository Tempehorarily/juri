### Rintis Kode (folder 3_akhdansh1__siagamagma)
Stack: Python FastAPI + Kotlin   Aspect: Implementasi
| Kolom | Mistakes | Practices | Skor (5+min(P,5)-M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8 | P2,P3,P5,P7 | 8 | see reports/facts/3_akhdansh1__siagamagma.json |

Mistakes: {"I8": "osv: anyio 4.9.0 GHSA-82r6-8w77-94w6 and certifi 2026.7.22 GHSA-6q48-6c7w-9gw2 CRITICAL in backend/requirements.txt (transitive)"}
Practices: {"P2": "backend/app/main.py:81 nosniff", "P3": "routers/disaster.py:95-96 Query ge/le bounds, pydantic models", "P5": "backend/tests/test_api.py 41 cases/103 asserts", "P7": "backend/app/main.py:86 /health"}
Notes: docs/KOMPONEN.md:48 says pip-audit clean; osv disagrees (UNLISTED); P4 not met: no central exception handler
