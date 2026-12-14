### Tangkuban Tech (folder 52_poggymacello__jangkau)
Type: git   Parts: BE (FastAPI) / FE dashboard (React+Vite) / static prototype / data build script   Stack: Python FastAPI + SQLite, React + MapLibre   Commit: 669c939 2026-12-13 23:28:42 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4 | 6 | S4: backend/app/gateway/client.py:79-81 is the only MAGMA caller (others import it: gateway/sumber.py:66,86, main.py:75); K1 no: SQLite backend/app/store.py:16 on the VPS disk (deploy/jangkau.service:38); K2 no: store.py:21-46 CREATE TABLE; K3 no: Merapi level literal data.ts:52 is a labelled simulation (components/sumber-label.tsx:54-67); K4 no: CPD dup_pct=0.0; K5 N/A: no proprietary component (OpenFreeMap, optional OpenAI-compatible LLM with configurable base URL llm.py:38-39, standard Web Push + ntfy) |

Flags: none (no proprietary families)
Strength: one clean MAGMA client module, persistent SQLite storage with schema in code, simulation clearly separated from live data.
Weakness: no compose, no versioned migrations (BORDERLINE-S2-SINGLE), no startup config check, CI builds but does not ship an artefact, no dependency bot or monitoring.
Confidence: high   Not verified: whether the live deployment uses the systemd/Caddy setup as in deploy/ (static review only); one ecmascript file skipped by CPD.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
