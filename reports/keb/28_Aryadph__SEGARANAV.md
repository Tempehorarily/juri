### The Blackest Anomaly V2 (folder 28_Aryadph__SEGARANAV)
Type: git   Parts: BE (FastAPI on Vercel) / FE (static Leaflet) / mobile (.NET MAUI WebView)   Stack: Python, JS, C#   Commit: 593eb57 2026-12-13
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K4 | S4 | 5 | K4: CPD dup_pct=83.3; frontend/script.js:1 = mobile/Resources/Raw/wwwroot/script.js:1 (1195 lines), frontend/offline_guard.js:6 = mobile/.../offline_guard.js:6; no sync script (mobile/SegaraNavMaui.csproj:41 only packs Resources\Raw). S4: all MAGMA calls in backend/main.py:131-138 and :159-177; no other own file calls MAGMA. |

K1 N/A (only caches and per-device localStorage). K2 N/A (no database). K3 no: defaultLevel literals (frontend/script.js:15, :128, :216) are replaced by the MAGMA status fetch (script.js:436, :475, :1132, :1194); they stay only when the fetch fails. K5 N/A (no proprietary components: Leaflet, OSM, Overpass, Vercel hosting).
S1, S2, S3, S5, S6, S7 no: no compose, no DB, env check only on the request path (main.py:125-129), no CI, no dependency bot, no monitoring.

Flags: none (PROPRIETARY families: none)
Strength: one MAGMA client module in the backend, with a token cache and a fallback.   Weakness: the mobile app has a hand-kept full copy of the web frontend, so every change must be made twice.
Confidence: high   Not verified: whether the GitHub Pages frontend is deployed from frontend/ or the root index.html (no deploy config).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Score now: **4** (M: K3,K4; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
