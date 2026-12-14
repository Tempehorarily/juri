### Tektok (folder 82_rivzee__VolcaAlert)
Type: git   Parts: FastAPI backend + static HTML/JS frontend (one part, Vercel serverless); design build script   Stack: Python FastAPI, Leaflet   Commit: 3dd751b 2026-12-13 23:41:45 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K3 | S4 | 5 | K3: literal levels app/volcano_catalog.py:204 (Merapi 3), :96; served always by app/magma_client.py:77-95, :97-131; shown as current at app/static/index.html:786-788, :828, :856, :632-633 ("TERBARU"), :1007. S4: all MAGMA calls in app/magma_client.py:143, :174 |

- K1 no: only in-memory store is the operator broadcast log BROADCAST_HISTORY (app/main.py:49, :179); judged an output log (BORDERLINE-K1-LOG note). K2 N/A (no DB). K4 no: CPD dup_pct 1.7. K5 no: Esri tiles (index.html:741) sit in a layer switcher with OSM as default (index.html:733, 745-750).
- S1, S2, S3, S5, S6, S7 no: no compose, no DB/migrations, no startup validation (all getenv defaults), no CI, no dependency bot, no monitoring.

Flags: PROPRIETARY (Esri/ArcGIS tiles, not counted)
Strength: MAGMA access sits behind one client class with a configurable base URL, and notifications use open-source adapters chosen by config.   Weakness: the national directory and the volcano selector always show hard-coded volcano levels, so they are never refreshed from MAGMA.
Confidence: medium   Not verified: whether Toni counts an in-memory broadcast log as K1; the inline frontend JS is outside the CPD measure.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **5** (M: K3; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
