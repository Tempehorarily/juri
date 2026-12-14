### Akatsuki (folder 86_drive)
Type: drive/zip   Parts: backend (Go), frontend (Next.js 16), mobile (Flutter Android), deploy   Stack: Go chi + SQLite, Next.js/React/pnpm, Flutter   Commit: drive/zip (REVISION.txt: 63472e96da19)
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q2,Q3,Q4,Q6,Q7 | 8 | D10: README.md:48 lists `qna.md` (not in source) and README.md:47 says docs/ holds rules + MAGMA API docs (docs/ has only SUBMISSION_AUDIT.md). D11: .env.example:16 points to docs/MAGMA_API_Documentation.md (missing). Q2 contracts/openapi.yaml (19 paths, README.md:33); Q3 deploy/vps/README.md:9-14; Q4 README.md:11-17; Q6 README.md:38-48 + test commands README.md:80,92,100; Q7 README.md:29, frontend/README.md:40 |

Flags: DOC-OUTSIDE-REPO (demo/video page and private dev repo, README.md:7,63)
Strength: Complete run steps per part, full env template, 100% component inventory with name/version/source/licence, scan results, OpenAPI contract, deploy guide.
Weakness: Structure table and env template point to files (qna.md, MAGMA API doc copy) that were left out of the export; no architecture diagram.
Confidence: medium (D10/D11 both stem from the export omitting files; SPEC/PRODUCT/DESIGN treated as spec/brief docs)
Not verified: commands were not run; test counts in SUBMISSION_AUDIT.md treated as a dated audit snapshot.
