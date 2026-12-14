### SRAWUNG BUMI (folder 25_drive)
Type: drive (full zip extracted to 25_drive/_extracted/SRAWUNG_CODE-main)   Parts: fullstack Next.js   Stack: Next.js 16 / TypeScript, pg, MapLibre, Supabase PostGIS, Vercel   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6 | Q1,Q3,Q4,Q7 | 8 (5 + 4 - 1) | D6: README.md:176-191 has columns Komponen/Versi/Lisensi only, so no source for any entry (0/20 direct runtime deps, package.json:28-49). Q1: README.md:56-76 mermaid architecture. Q3: README.md:153-157 Vercel + Supabase deploy with env vars. Q4: docs/panduan-eo.md:7-37 step-by-step with screenshots. Q7: README.md:199-206 Keterbatasan |

Not fired: D1 (README.md:1,31,37-49), D2 (README.md:142-151), D3 (.env.example + README.md:148), D4 (README.md:65-69,99-112,133), D5 (README.md:55-79), D8 (all scripts/files/env names exist), D9 (README.md:136 npm audit 0 vulns), D10 (versions, ports, intervals, counts, platform all match the source), D11 (all 36 relative links resolve; no placeholders). Q2 no (1 of 42 own routes documented), Q6 no (no structure map).

Flags: DOC-OUTSIDE-REPO (demo URL and magma.esdm.go.id links only; not followed)
Strength: Thorough, accurate README plus EO/Admin/methodology guides whose numbers (API intervals, cooldowns, simulation radii, AHP matrix) match the code and config exactly.
Weakness: The component list has no source column, and there is no own-API reference or project structure map.
Confidence: high   Not verified: Screenshots were not opened (Q4 rests on the text steps); the 25_drive/GIT partial copy was not read (outside SCAN_DIRS).
