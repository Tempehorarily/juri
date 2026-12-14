### Sahabat Selamanya (folder 78_ryanmaulanabp__GEO-GUARD)
Type: git   Parts: fullstack (Next.js app + API routes)   Stack: Next.js 16 / TypeScript, MapLibre GL, Leaflet   Commit: a7dcdc5 2026-12-13 22:56:03 +0700
Aspect: Keberlanjutan (row 78, live row 77)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K5 | S4 | 5 | K5: Esri/ArcGIS reference tiles always loaded, components/Map2DLeaflet.tsx:1096, components/GlobeMap.tsx:170,178 (default basemap eox-sentinel, GlobeCanvas.tsx:93); no switcher/config reaches the unused 'osm' option, no open alternative named for Esri. S4: all MAGMA calls go through lib/magma-client.ts (:71 base URL, :214 the only fetch, :369/:452/:518 exports); no other own file calls a MAGMA host. |

Other items: K1 no (only caches/tokens server-side; chat history in browser localStorage, AppShell.tsx:91). K2 N/A (no database). K3 no (status literals lib/simulation-data.ts:95 only in user-selected simulation mode, AppShell.tsx:374; magma-fallback only in catch, volcanoes/route.ts:88). K4 no (CPD dup_pct 0.2%). S1, S2, S3, S5, S6, S7 no (no compose, no DB, env checks only in request handlers, no CI, no dependency bot, no monitoring).

Flags: PROPRIETARY (Esri/ArcGIS tiles: counted; OpenRouter LLM: not counted, optional at app/api/assistant/route.ts:379 and Ollama named at README.md:101). UNLISTED: lib/ai-client.ts (configurable AI_BASE_URL) is never imported; the live route hard-codes the OpenRouter URL (route.ts:20), so README's "switch to Ollama via env only" does not match the code.
Strength: Clean single MAGMA client module with caching and timeouts; very low duplication.   Weakness: Map overlays depend on Esri tiles with no open alternative; no deploy/ops tooling (CI, compose, monitoring, startup config check).
Confidence: medium   Not verified: whether the Esri overlay counts as "required" (map works visually without labels, but code always loads it); runtime behaviour not run.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes, K5:yes>no.
- Main session 14 Dec 2026: vendored maplibre copy excluded from CPD; K4 stays no (0.2% -> 0.7%).
- Score now: **5** (M: K3; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
