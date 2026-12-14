### Rintis Kode (folder 3_akhdansh1__siagamagma)
Type: git   Parts: backend (FastAPI), android (Kotlin/Compose)   Stack: Python 3.12, Kotlin 1.9.24   Commit: 042f769 2026-12-13 08:17:15 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q1,Q2,Q3,Q6,Q7 | 8 | D10: README.md:28 "25 tes" vs backend/tests/test_api.py 30 test functions (+parametrize x3 at :198). D11: docs/DOKUMENTASI.md:95 "APK: [ISI]". Q1 README.md:14-20; Q2 README.md:62-72,37; Q3 README.md:39-58,83; Q6 README.md:7-12 + 88-93; Q7 README.md:32-34,47-48 |

Flags: DOC-OUTSIDE-REPO (README.md:41 Postman docs, DOKUMENTASI.md:93-94 repo and video links)
Strength: Accurate, complete docs: component list with versions/sources/licences matching manifests, dependency scan results, MAGMA endpoint table, own API table, concrete run/test/deploy commands that all exist.
Weakness: A leftover "[ISI]" placeholder for the APK link and a stale test count (25 vs 30+).
Confidence: medium (Q3/Q7 borderline; either flip gives 7)   Not verified: external links (not followed); deployed demo; claims about git history having no credentials.
