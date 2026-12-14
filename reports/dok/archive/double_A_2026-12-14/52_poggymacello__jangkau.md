### Tangkuban Tech (folder 52_poggymacello__jangkau)
Type: git   Parts: backend (FastAPI) + web/dashboard (React/Vite PWA); static mockups web/prototype, web/design-system; offline data/ tool   Stack: Python, TypeScript   Commit: 669c939 2026-12-13 23:28:42 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 8 | D10: web/dashboard/README.md:42 says `/` is the map + ops panel, but src/routes/index.tsx:4-5 is the landing page (map at /dasbor, src/routes/_app/dasbor.tsx:4); docs/KEAMANAN.md:87 says the live accuracy check is not done yet, but docs/AKURASI_2026-12-12.md:83-91 shows it was. D11: docs/KEAMANAN.md:3 refers to `00_INFO.md`, and web/design-system/README.md:10,186 to `referensi-ui-jangkau.md`. Neither file is in the source. Q1 docs/DEPLOY.md:9-11; Q2 backend/openapi.yaml (README.md:235); Q3 docs/DEPLOY.md:76-151; Q4 README.md:94-130; Q6 README.md:276-289 + :254-262; Q7 backend/app/parser/LAPORAN.md:87-99, docs/KEAMANAN.md:83-88 |

Flags: none
Strength: very complete docs. Install and replay steps, a full env template, a MAGMA usage table, an SBOM covering 100% of runtime deps, audit results, an OpenAPI file and a VPS deploy guide.
Weakness: some docs are stale. One wrong route in the dashboard README, a "not yet tested" note in KEAMANAN that another doc contradicts, and references to two files that are not in the repo.
Confidence: high   Not verified: branch names and whether the repo is private (DEPLOY.md:91,107); runtime behaviour. UNLISTED: DEPLOY.md:87 mentions VITE_GOOGLE_MAPS_KEY, which no code reads.
