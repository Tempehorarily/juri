### Magma Mia! (folder 6_wise78__rantai-siaga)
Type: git   Parts: backend (Python/FastAPI, api + worker), frontend (React/Vite PWA)   Stack: Python 3.12, FastAPI, SQLite, React 19, Vite, Caddy, ntfy   Commit: af75786 2026-12-13 12:27:01 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q2,Q3,Q4,Q6,Q7 | 9 | D10: Panduan_Lengkap_Rantai_Siaga.pdf p.59 (13.5) and p.65 (ch.17) say "pytest 149 tes" and "Playwright 10 tes"; the source has 216 backend test functions (README.md:215 also says 216) and 27 e2e test() calls in 6 files. Q1 README.md:72-88 Mermaid; Q2 PDF p.57 route table; Q3 PDF p.66 + README.md:201-202; Q4 README.md:36-46, 122-127; Q6 docs/DEMO.md:172-186 + README.md:211-217; Q7 README.md:220-228 |

No-mistake checks: D1 README.md:5-115; D2 README.md:186-209 (both parts); D3 .env.example covers all 15 vars in config.py; D4 README.md:129-147; D5 README.md:160-170; D6 docs/COMPONENTS.md covers 17/17 direct runtime deps; D8 all 13 commands/paths exist; D9 docs/SECURITY.md:113-122 (pip-audit, npm audit); D11 none found.
Flags: DOC-OUTSIDE-REPO (video release and uv links in README.md:30,34,55,188; not followed)
Strength: complete, accurate README plus a 69-page PDF guide with architecture, the team's own route table, deploy steps, troubleshooting and a 100% component list.
Weakness: the PDF's test counts (149 backend, 10 e2e) are stale against the code and README (216 backend, 6 files with 27 e2e tests).
Confidence: high   Not verified: whether the PDF's 46-screenshot claim is exact; the design spec and plan in docs/superpowers (pre-build plans, not checked for D10/D11); the external video.
UNLISTED: frontend/README.md is an unmodified Vite template; COMPONENTS.md lists @types/react (a devDependency) as runtime.
