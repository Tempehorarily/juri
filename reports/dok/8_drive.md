### Let Lumpoe (folder 8_drive)
Type: drive (two zips, extracted)   Parts: BE (magma-backend, Express on Vercel serverless) + FE (magma-app, React/Vite on Vercel)   Stack: Node.js, Express 4, React 19, Vite 8, Leaflet   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D11 | Q2,Q3,Q4,Q7 | 8 | D11: magma-app/README.md:6 links `./DOKUMENTASI_LOMBA.md`, which is not in the submitted source (find + unzip -l). Q2: Dokumentasi_SIGAP_Let_Lumpoe.pdf pp.11-12 (printed 7-8) Tabel 3, the 44 own proxy endpoints with method, path and path params. Q3: PDF p.12-13 (printed 8-9) s3.4, Vercel with two projects, vercel.json rewrite, api/index.js, prod env MAGMA_BEARER_TOKEN. Q4: PDF pp.19-27, 26 captioned screenshots. Q7: PDF s3.4 items 2-4 (login off in prod, /tmp storage resets, polling/Web Push local only). |

Checked and not a mistake: D1 (PDF s1.1-1.4, BAB II; FE README), D2 (PDF s5.1 + both READMEs: Node/npm, cp .env.example, npm install/start/dev), D3 (MAGMA_APP_ID/SECRET_KEY in BE README:13-14 and .env.example), D4 (PDF s3.2 Tabel 3, s2.1, s3.1), D5 (PDF s3.1, Tabel 4, s3.4), D6 (PDF Tabel 5 + 7 cover 12/12 direct runtime deps with name, version, source and licence), D8 (all commands, scripts, files and env names exist), D9 (PDF s4.4 npm audit, 0 vulnerabilities, for FE and BE), D10 (versions, ports 4000/5173, 44 routes, Vercel platform, feature statuses and component names all match). D7 HELD, Q5 DROPPED. Q1 no (only UI screenshots and the cover logo), Q6 no (no structure map).

Flags: DOC-OUTSIDE-REPO (GitHub, Vercel and YouTube links in the PDF and two .docx link files)
UNLISTED: PDF s5.1 says "Node.js 18 LTS or newer", but the lockfile pins vite 8.4.2 (needs Node ^20.19 or >=22.12) and react-router 7 (needs >=20). There is no `engines` field in the team manifests, so this is not D10 under rule (b); the juror decides. Also: s5.1 has no `cd ..` between the backend and frontend steps; FE README:23 assumes `../magma-backend` side by side; Google Maps satellite layer listed (proprietary).
Strength: thorough 27-page PDF with full component and licence tables, an endpoint map, an npm audit result, deployment notes and 26 captioned screenshots, all accurate against the code.
Weakness: no architecture diagram or structure map; the FE README links a missing DOKUMENTASI_LOMBA.md.
Confidence: medium (Q2 and Q3 are borderline; the Node 18 claim is left as UNLISTED)   Not verified: outside links (not followed); the .docx files were read as text only.
