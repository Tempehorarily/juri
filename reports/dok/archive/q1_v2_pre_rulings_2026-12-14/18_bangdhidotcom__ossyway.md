### OSSYWAY (folder 18_bangdhidotcom__ossyway)
Type: git   Parts: FE (Vite SPA) / BE (Cloudflare Worker + KV) / Android (Capacitor)   Stack: React 18 + TS + Vite, Cloudflare Workers, Capacitor 9   Commit: 94aff41 2026-12-13 19:00:01 +0700
Aspect: Dokumentasi (row 18, live row 17)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 6 (5 + 5 - 4) | see below |

Mistakes:
- D6: docs/COMPONENTS.md:9-20,33 lists all 11 runtime deps with name/version/licence, but there is no source field for any entry (0% complete).
- D8: docs/API_MAGMA_USAGE.md:165, wrangler.jsonc:9 and .env.example:20 tell the reader to set `WORKER_URL` in .env. The code reads only `VITE_WORKER_URL` (src/lib/magmaClient.ts:23).
- D10: README.md:218 lists a Footer component that does not exist in src/components/layout. docs/OSSYWAY-Dokumentasi.html:597 (PDF p.12) says `GET /api/magma/status`, but the Worker has only /api/volcano/* routes (workers/ai-proxy.ts:1130-1176). It also says KV cache "1 jam", but the code uses 10 min (ai-proxy.ts:279). README.md:238 says "19 paket langsung", but package.json has 22.
- D11: docs/API_MAGMA_USAGE.md:6 tells the reader to "lihat `.env`", which is gitignored and not in the source.

Practices: Q1 ASCII architecture diagram (docs/API_MAGMA_USAGE.md:67-81). Q2 own endpoint registry (API_MAGMA_USAGE.md:98-112). Q3 deploy guide covering Cloudflare Pages, worker:deploy and wrangler secret put (README.md:154-161, wrangler.jsonc:2-9). Q4 step-by-step scenarios A-D plus 7 captioned screenshots (PDF p.7-11). Q6 structure map plus developer notes (README.md:197-234, :195, :265-272). Q7 troubleshooting table (PDF p.18). P=6, capped at 5.

Flags: DOC-OUTSIDE-REPO (Google Drive folder README.md:24, GitHub release links README.md:11/25, Postman docs API_MAGMA_USAGE.md:5)
Strength: very complete docs. Includes MAGMA flow, endpoint registry, deploy steps, usage guide with screenshots, troubleshooting and an npm audit result.
Weakness: the 19-page PDF/HTML guide describes an older or imagined backend (/api/magma/*, 1-hour cache, extra KV keys) that the code does not match. The WORKER_URL env name is wrong.
Confidence: medium (D6 and D11 are borderline: only the source field is missing, and the only unfinished item is a reference to the gitignored .env).
Not verified: external links (not followed). PDF read as text (pdftotext); its images were checked only as existing files referenced by the HTML source.
