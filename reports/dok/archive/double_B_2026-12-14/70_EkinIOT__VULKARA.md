### PlsJuara (folder 70_EkinIOT__VULKARA)
Type: git   Parts: backend (FastAPI) + web (static HTML/JS served by the backend)   Stack: Python FastAPI, SQLAlchemy/SQLite, plain JS   Commit: 7a31cf4 2026-12-10 20:08:50 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q6,Q7 | 7 | D10: README.md:45 "Python 3.11 atau lebih baru" vs docs/KOMPONEN.md:47 "Python 3.10 atau lebih baru". Q1: docs/PENJELASAN-KODE.md:7-21 ASCII architecture diagram. Q6: README.md:23-41 structure map + README.md:74-79 test commands. Q7: docs/PENJELASAN-KODE.md:116-122 limitations. |

Not mistakes: D1 README.md:1-19; D2 README.md:45-66; D3 .env.example + README.md:83-92; D4 N/A (no MAGMA call in code: magma_client.py:219-236 live client only raises); D5 PENJELASAN-KODE.md:7-23; D6 KOMPONEN.md:9-39, 6/6 direct deps with version + licence, source PyPI stated for all at KOMPONEN.md:5 (borderline: no per-row source column); D8 all 13 commands/paths exist; D9 KOMPONEN.md:65-67 pip-audit "No known vulnerabilities found"; D11 none.
Flags: none
Strength: Accurate, well-checked docs: component versions equal the lock file, test count (25), defaults and endpoints all match the code; honest status of unimplemented parts.
Weakness: No API reference, deployment guide or usage guide; two docs disagree on the minimum Python version.
Confidence: medium (D6 depends on accepting a blanket "source = PyPI" statement as the source field; if a per-row column is required, D6 = yes and score 6)
Not verified: nothing run (static only); Python 3.10 vs 3.11 compatibility not proven by any manifest.
