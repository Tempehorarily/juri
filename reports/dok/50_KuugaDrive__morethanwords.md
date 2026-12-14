### BLU-MABENTI (folder 50_KuugaDrive__morethanwords)
Type: zip (GitHub snapshot, no .git)   Parts: backend (FastAPI + Valkey), frontend (React/Vite/nginx), scripts (data preprocessing)   Stack: Python, JavaScript, Docker Compose   Commit: drive/zip (morethanwords-7ecf36e)
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q2,Q3,Q4,Q6 | 9 | D10: README.md:29,68 say "41 kecamatan" for the kecamatan ranking/deep-dive; Dokumentasi/Panduan_GeoCluster-ID.pdf p.8 (Gambar 7) says the same table has "40 kecamatan"; bogor_grid.json has 40 distinct districts, bogor_analysis.py:640-724 builds the table from them. Q1 README.md:40-51 ASCII diagram; Q2 README.md:64-72 + Swagger :93; Q3 docker-compose.yml + frontend/Dockerfile production build, README.md:80-89; Q4 PDF p.2-14, 13 captioned screenshots with steps; Q6 README.md:106-135 map + README.md:95-102 data-rebuild note |

Paths are relative to `source_code/50_KuugaDrive__morethanwords/morethanwords-7ecf36ef0ca5b0099343153880968f1f7aedf153/`.
Checked and clean: D1 (README.md:1-34), D2/D3 (README.md:76-93, env.example, config defaults), D4 (README.md:53-62), D5 (README.md:38-51), D6 (13/13 runtime deps with version, URL, licence, README.md:159-187), D8 (all commands/paths exist), D9 (pip-audit + npm audit, README.md:201-208), D11 (no placeholders). Versions, ports, the 8 own endpoints, structure map and PDF counts (45 RS, 135 Pemda, totals, zone counts) all match the source.
Flags: none (UNLISTED: the optional preprocessing script needs raw `data-maben/` (>100 MB, gitignored), and no download source is given; AI disclosure present at README.md:219, D7 held)
Strength: complete README (MAGMA endpoints, full component list, audit results) and a 14-page illustrated user guide.   Weakness: no limitations/troubleshooting section; the kecamatan count (41 vs 40) differs between README and PDF.
Confidence: medium   Not verified: D10 is borderline (bogor_summary.json says districts_identified=41). Q3 is borderline: the compose is the production stack, but the README calls it a local run and names no host. Q6 is borderline: the dev note is about rebuilding data. Without D10 the score would be 10. Without Q3 or Q6 it would be 8.
