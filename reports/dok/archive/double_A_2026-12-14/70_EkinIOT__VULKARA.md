### PlsJuara (folder 70_EkinIOT__VULKARA)
Type: git   Parts: backend (FastAPI, serves web/) + web (static HTML/CSS/JS)   Stack: Python FastAPI, SQLAlchemy/SQLite, plain JS   Commit: 7a31cf4 2026-12-10 20:08:50 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q1,Q6,Q7 | 6 | D10: README.md:45 "Python 3.11 atau lebih baru" vs docs/KOMPONEN.md:47 "3.10 atau lebih baru"; D11: docs/KOMPONEN.md:67 leftover "Jalankan ulang sebelum pengumpulan dan ganti baris ini..."; Q1: docs/PENJELASAN-KODE.md:7-21 ASCII diagram; Q6: README.md:21-41 structure map + README.md:74-81 tests/scan; Q7: docs/PENJELASAN-KODE.md:183-189 limitations |

D1 no (README.md:1-17), D2 no (README.md:45-66), D3 no (README.md:85-92 + .env.example), D4 N/A (no MAGMA call in code: magma_client.py:112-117 live client only raises), D5 no (PENJELASAN-KODE.md:7-23), D6 no (KOMPONEN.md:9-39, source PyPI stated at :5 for all; 6/6 direct deps = 100%; borderline, see below), D7 HELD, D8 no (all commands/files/env names exist), D9 no (KOMPONEN.md:65-67 pip-audit result).
Q2 no (no methods/endpoint table, no OpenAPI), Q3 no (no platform/deploy steps), Q4 no (short demo note only), Q5 DROPPED.

Flags: none
Strength: Accurate, well-checked docs: every command, file and env name exists; full component list with pip-audit result; frank limitations section.
Weakness: Two docs disagree on the minimum Python version, a leftover to-do line in KOMPONEN.md, and no API reference, deploy guide or user guide.
Confidence: medium (D6 borderline: the source is given once for the whole table, not per row; with a literal reading of the "no source column" ruling, D6 is yes and the score is 5).
Not verified: whether the app really runs on Python 3.10 (static review only); outside reference links (pypi.org, python.org, sqlite.org) not opened.
