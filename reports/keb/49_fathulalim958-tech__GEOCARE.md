### Tim dadakan (folder 49_fathulalim958-tech__GEOCARE)
Type: git   Parts: fullstack (Next.js app + API routes)   Stack: Next.js 15 / TypeScript / maplibre-gl   Commit: 473e27c 2026-12-13 19:09:37 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1 | S4 | 5 | K1: src/services/reports/store.ts:5,92,110,116 (officer incident reports only in process memory, written by src/app/api/reports/route.ts:224 and [id]/route.ts:103,156). S4: all MAGMA calls in src/services/magma/ (http.ts, tokenManager.ts:224-232, client.ts:420-422,736-743); others import magmaService. |

Other items: K2 N/A (no database); K3 no (mockData.ts levels are labelled simulation, replaced by live adapter when USE_MOCK_MAGMA=false; TopHudBar.tsx:208-211); K4 no (CPD dup_pct 0.0); K5 no (Esri overlay has OSM basemap in switcher, CommandCenterShell.tsx:69-72; LLMs optional, orchestrator.ts:33-41,586-588). S1, S2, S3, S5, S6, S7 no (no compose, DB, startup validation, CI, dependency bot, monitoring).

Flags: PROPRIETARY (Esri/ArcGIS tiles, Groq, OpenAI, Gemini; 4 families, 0 counted)
Strength: clean single MAGMA client module and almost no duplicated code.   Weakness: incident reports live only in server memory, and there is no deploy/CI/monitoring setup.
Confidence: high   Not verified: real deploy target (no deploy config; README mentions Vercel); whether production sets USE_MOCK_MAGMA=false (code default is mock).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **5** (M: K1; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
