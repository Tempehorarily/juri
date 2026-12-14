### Tim Hore (folder 95_ammarzhrn__sigap-magma)
Type: git   Parts: fullstack (Next.js route handlers + React/Leaflet UI)   Stack: Next.js 16, TypeScript, React 19, Leaflet   Commit: 0568ac8 2026-12-14 00:29:02 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | - | 5 | K1 no: user data only in browser localStorage (FloatingCard.tsx:95,1309; page.tsx:55,76); K2 N/A: no database; K3 no: status from MAGMA (magmaAdapter.ts:554, :97-101); K4 no: CPD dup_pct=0.4; K5 no: Esri tiles og/route.tsx:138 with OSM fallback :139. S4 no: wms/route.ts:32,82 calls MAGMA base URL outside magmaClient.ts. No compose, migrations, startup validation, CI, dependency bot or monitoring. |

Flags: PROPRIETARY (Esri/ArcGIS tiles for OG image, not counted: OSM fallback wired in code)
Strength: Clean, server-only MAGMA client (src/lib/magmaClient.ts) used by almost all routes; very low duplication (0.4%); no proprietary lock-in.
Weakness: No delivery/ops scaffolding at all (no deploy config, CI, dependency updates, monitoring, startup config check); WMS proxy bypasses the MAGMA client.
Confidence: medium (S4 borderline: BORDERLINE-S4-ASSET, server WMS proxy; if ruled an asset fetch, S4 = yes and score 6)
Not verified: deploy target (no config in repo); runtime behaviour (static review only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
