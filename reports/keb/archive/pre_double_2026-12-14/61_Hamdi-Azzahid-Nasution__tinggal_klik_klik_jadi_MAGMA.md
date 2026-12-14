### tinggal klik klik jadi (folder 61_Hamdi-Azzahid-Nasution__tinggal_klik_klik_jadi_MAGMA)
Type: git   Parts: BE (FastAPI) + FE (React/Vite via nginx), plus hand-run Python scripts   Stack: Python, TypeScript   Commit: 026edba 2026-12-13 21:48:58 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K4,K5 | S1,S4 | 5 | K4: CPD dup_pct=3.5 (script/analisis_dampak_bandara.py:58 = testing/uji_kec_terdampak.py:9; air_quality/service.py:186 = weather/service.py:193). K5: CARTO basemap required, frontend/frontend/src/lib/basemap.ts:8, AshMap.tsx:52, PlumeImpactMap.tsx:193, no alternative. S1: docker-compose.yml:4,39 (backend + web). S4: backend/services/magma/client.py:161, auth.py:74, the only MAGMA callers |

K1 N/A (no user data kept), K2 N/A (no database), K3 no (frontend demo values in services/mock.ts carry a "DEMONSTRATION DATA" label and their date; backend mock only in mock mode; the deployed snapshot is dated and labelled; live mode fetches MAGMA). S2, S3, S5, S6, S7 no (no DB, settings all have defaults, no CI, no dependency bot, no monitoring).

Flags: PROPRIETARY (CARTO basemaps, counted)
Strength: clean MAGMA client package (auth, token, client, all mock/snapshot/live modes) and a compose file for the full stack.   Weakness: hand-copied helpers between the weather and air-quality services and between scripts; the CARTO basemap has no open alternative.
Confidence: high   Not verified: the CPD filter missed the testing/ folder (K4 is still about 2.2% without it); Vue/HTML not involved.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, K5:yes>no.
- Score now: **7** (M: K4; P: S1,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
