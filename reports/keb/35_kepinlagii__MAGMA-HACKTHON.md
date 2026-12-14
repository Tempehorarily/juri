### Cidang (folder 35_kepinlagii__MAGMA-HACKTHON)
Type: git   Parts: fullstack (Next.js UI + API routes)   Stack: Next.js 16, React 19, TypeScript, Leaflet   Commit: fbe6a38 2026-12-14 00:20:44 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K3 | S4 | 5 | K3: src/components/magma/MagmaApp.tsx:71-205 (hard-coded levels/status, e.g. :111-112), :1443 (UI list from the constant), :654/:666 and :720-722 (home shows status and "Diperbarui x menit lalu", 3/18/46 counts, no demo label, no date); UI never calls own /api routes (only fetch: Nominatim :1458). S4: all MAGMA calls in src/lib/magma/client.ts:42,:65; routes use magmaGet. |

K1 N/A (no user data kept; tokenCache client.ts:6 is a cache). K2 N/A (no database). K4 no (CPD dup_pct=0.0, 22 files). K5 N/A (OSM tiles LeafletMap.tsx:61, Nominatim; Vercel is hosting only). S1/S2/S3/S5/S6/S7 no: no compose, no DB/migrations, credential check only per request (client.ts:31-33), no CI, no Dependabot/Renovate, no monitoring.

Flags: none (no proprietary runtime component; UNLISTED: MAGMA-backed API routes exist but the shipped UI does not use them)
Strength: clean single MAGMA client module with token cache and configurable base URL.   Weakness: the UI shows hard-coded volcano statuses as current; the live API routes are not wired to the screen.
Confidence: high   Not verified: deployed app behaviour (static review only); whether Vercel env sets MAGMA_USE_MOCK=false (does not affect K3, since the UI does not call the routes).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **5** (M: K3; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
