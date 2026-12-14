### Baru Selesai UAS Berangkat Ke Bandung (folder 68_ZimrionVarethos__wero)
Type: git   Parts: mobile (Flutter, root) + web/backend (Next.js, `web/`) + Supabase migrations   Stack: Flutter/Dart, Next.js 16/React 19/TS, PostgreSQL/PostGIS, Vercel   Commit: d1435a4 2026-12-13 22:20:36 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D11 | Q1,Q3,Q4,Q6,Q7 | 9 | D11: README.md:49 video poster links to `[video-demo]`, defined at README.md:290 as `#video-demo` (self-link); docs/assets/readme/README.md:27-33 says it stays so "sebelum link diisi". Q1: README.md:55 system-flow.svg (MAGMA -> Backend + cache -> app, + SOS flow). Q3: docs/DEPLOYMENT.md:4,12-20 (Vercel, Root Directory web, prod env vars). Q4: README.md:41-45, 57-59. Q6: README.md:224-233 + 243-255, 215. Q7: README.md:265-273, docs/DEPLOYMENT.md:27-33. |

D1-D10 all clear: description README.md:7-71; install/run for web (README.md:103-110) and mobile (:180-184); web/.env.example covers every env var read in code; MAGMA use README.md:73-80; stack/architecture README.md:82-92; component CSVs (docs/components-flutter.csv, docs/components-web.csv) with name/version/source/licence cover 33/33 direct runtime deps; every documented script/path exists; npm audit + OSV Pub scan results in docs/audits/; 17 factual claims checked (versions, Node 24.x, pages/routes, structure map, Vercel, limits, counts) all match.

Flags: DOC-OUTSIDE-REPO (website, Vercel/YouTube/OSM/eslint reference links; not followed)
Strength: very complete and accurate docs: full component inventory with licences, attached scan results, deployment and troubleshooting guide, structure map and dev checks.   Weakness: demo video link left unfilled (self-referencing placeholder); no reference for the team's own API.
Confidence: medium (D11 and Q4 are borderline calls)   Not verified: external links; Flutter screen-level claims beyond routes; UNLISTED: shared demo account served by /api/demo/credentials (SECURITY.md:32, no value in docs), mojibake in docs/DEPLOYMENT.md:4.
