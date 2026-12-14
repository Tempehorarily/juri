### Velography (folder 81_RyzzUnavailable__loka)
Type: git   Parts: fullstack (Node/Express server + vanilla JS Leaflet PWA)   Stack: Node.js 26, Express 5, Leaflet 1.9.4, Docker on Fly.io   Commit: fd80961 2026-12-14 02:35:53 +0800
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 8 | D10: docs/PETA.md:273-275 says Kata Siapa/Pijak are "Segera, tidak bisa dibuka", but public/menu.js:18-19 has `aktif: true` and README.md:72-74 says both are available. D11: docs/DOKUMENTASI.md:16 "[TAUTAN DIISI SEBELUM KIRIM]". Q1 DOKUMENTASI.md:138-145; Q2 CARA-KERJA-DATA.md:95-112; Q3 CARA-KERJA-DATA.md:205-225; Q4 README.md:280-289; Q6 PETA.md:385-395 + CARA-KERJA-DATA.md:227-245; Q7 README.md:122-125 |

Flags: DOC-OUTSIDE-REPO (README.md:42 demo video on Google Drive)
Strength: complete and accurate setup, env and MAGMA flow docs, component list 3/3 with all four fields, npm audit result, a real API reference and a deploy guide.
Weakness: an older doc (PETA.md) still describes Kata Siapa/Pijak as not built, and a placeholder for the video link was left in DOKUMENTASI.md.
Confidence: high   Not verified: the exact test count ("929 tes", README.md:216; 883 test()/it() lines found, plus some tests generated in loops); the DOKUMENTASI.md:381 anchor is broken (UNLISTED). PRODUCT.md (Impeccable AI skill context) and CLAUDE.md were treated as AI-assistant files; the design drafts in docs/desain/ were treated as plans.
