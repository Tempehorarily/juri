### Let Lumpoe (folder 8_drive)
Type: drive (two source zips, extracted)   Parts: BE (magma-backend, Node/Express on Vercel serverless) + FE (magma-app, React 19 + Vite on Vercel)   Stack: JavaScript/Node   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8 | Q2,Q3,Q4,Q5,Q7 | 9 (5 + 5 - 1) | D8: magma-app/README.md:6 points to ./DOKUMENTASI_LOMBA.md, which is not in the submission (only Dokumentasi_SIGAP_Let_Lumpoe.pdf exists). Q2: PDF p.11-12 Tabel 3 (method + path of the own proxy endpoints, path params; matches magmaRoutes.js:28-259). Q3: PDF p.12-13 §3.4 (Vercel, vercel.json rewrite, api/index.js entry, MAGMA_BEARER_TOKEN env in prod). Q4: PDF p.19-27 Lampiran, 26 captioned screenshots. Q5: PDF p.14 §4.1/§4.3 (login 1/hour, token reuse, TTL 60/300/3600 s, server-side credentials, attribution + disclaimer). Q7: PDF p.12-13 §3.4 items 2-4 (login disabled in prod, /tmp storage resets, no polling/Web Push on serverless). |

Main doc: `Dokumentasi_SIGAP_Let_Lumpoe.pdf` (27 pages; physical page = printed page + 4). D1-D6 and D9 are all met. D1: §1.1-1.4 and BAB II. D2: §5.1 plus both READMEs give Node 18+ and the npm commands. D3: MAGMA_APP_ID and MAGMA_SECRET_KEY are in the README and `.env.example`. D4: Tabel 3 maps all 44 endpoints. D5: §3.1 and §3.3. D6: Tabel 5 + Tabel 7 cover 12/12 runtime dependencies with all four fields. D9: §4.4 `npm audit` gives 0 vulnerabilities for both parts. D7 is HELD.
Missing practices: Q1 (no diagram; the only images are the cover logo and UI screenshots) and Q6 (no project structure map).

Flags: DOC-OUTSIDE-REPO (GitHub, Vercel and YouTube links in the PDF and in two link .docx files; not followed)
Unlisted: magma-app/README.md:23 links `../magma-backend/README.md`. The Drive extraction uses different folder names, so this is a folder-name difference only.
Strength: a complete 27-page PDF covering every required item, with a full component table and a MAGMA endpoint map.   Weakness: no architecture diagram or structure map, and the README links a doc file that was not submitted.
Confidence: medium (Q2, Q3 and Q7 are borderline. Q2 has method + path + path params but no example response. Q3 has no step-by-step Vercel setup. Q7's limits are in the deployment section, not a limitations section. If any one of these is dropped, P=4 and the score is 8.)
Not verified: outside links (by rule); whether `node server.js` really starts the server (root server.js only re-exports src/server.js, which calls listen when it is imported; static reading only).
