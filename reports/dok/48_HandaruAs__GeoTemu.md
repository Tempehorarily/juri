### Handaru ga mau jadi ketua (folder 48_HandaruAs__GeoTemu)
Type: git   Parts: backend (Go/Gin), frontend (React/Vite), ml (Python FastAPI, optional)   Stack: Go, React 19, Python   Commit: 68c4ce7 2026-12-13 22:21:05 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q3,Q6,Q7 | 7 | D10: README.md:142 says passwords are not written in the repo, but README.md:139-140 list them; README.md:28 points to a video link in the table at README.md:12-16, which has none. Q3: README.md:93,125-127. Q6: README.md:25,31-34 + 129-130. Q7: frontend/docs/analisis-paparan.md:21-23 |

Flags: DOC-OUTSIDE-REPO (live app, MAGMA, research links), UNLISTED (demo login in docs README.md:139-140, values not copied; govulncheck placeholder README.md:163; unused VITE_API_URL in frontend/.env.example; frontend/README.md is the Vite template)
Strength: Complete README: description, MAGMA usage, install for all three parts, and a component list covering 96% of direct runtime deps with version/source/licence.
Weakness: The README contradicts itself (passwords "not in repo", demo video "in the table"); there is no backend API reference, no diagram and no usage guide.
Confidence: medium (Q2 and Q6 are borderline calls; D10 rests on internal contradictions)
Not verified: hosting details (no deploy config in repo); the npm audit package count; the ml service is optional research.
