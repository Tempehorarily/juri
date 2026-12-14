### Info Proyek Kanda? (folder 20_westindolie__sigap)
Type: git   Parts: BE (sigap-api), mobile (sigap_app)   Stack: Node.js 22 (no npm deps, Vercel) + Flutter/Dart   Commit: a4e38ba 2026-12-13 19:05:18 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 7 (5 + 5 - 3) | D6 THIRD_PARTY.md:7 app table has no source column (0/11 pubspec deps complete); D8 sigap-api/README.md:17 `cp .env.example .env`, no .env.example in source (gitignored by sigap-api/.gitignore `.env*`); D11 sigap-api/THIRD_PARTY.md:11 points to gitignored `sigap-preview/vendor/` |

Practices: Q1 sigap_app/README.md:11-16 ASCII diagram; Q2 sigap-api/README.md:32-90 endpoint table + response examples; Q3 sigap-api/README.md:25-30 Vercel/self-host with env vars; Q4 README.md:45-50 step-by-step demo flow; Q6 sigap-api/README.md:100-113 structure + :20 npm test; Q7 README.md:55-59 known limitations.
No mistake: D1-D5, D9 (npm audit result sigap-api/THIRD_PARTY.md:16-22), D10 (14 claims checked: versions, port 8797, endpoints, structure maps, Vercel, cache TTLs, feature status all match).
Flags: DOC-OUTSIDE-REPO (web links only: production URL, GitHub Releases, attribution URLs; not opened)
Strength: Accurate, well-cross-checked docs: endpoint contract, architecture, limitations and npm audit result all match the code.
Weakness: Env template referenced but never committed; app component list lacks a source field; reference to a gitignored prototype folder.
Confidence: high   Not verified: GitHub Releases APK name (external); D7 held.
