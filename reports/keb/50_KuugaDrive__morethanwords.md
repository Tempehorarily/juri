### BLU-MABENTI (folder 50_KuugaDrive__morethanwords)
Type: git (GitHub zip snapshot, no own .git)   Parts: backend (FastAPI), frontend (React/Vite via nginx), scripts (hand-run preprocessing)   Stack: Python, JS   Commit: drive/zip (morethanwords-7ecf36e)
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1 | 6 | S1 docker-compose.yml:3-54 (valkey + backend + frontend); K1 no (read-only API, checklist in localStorage formatters.js:142); K2 N/A (no DB); K3 no (volcano status from VAR fetch magma_client.py:1145,1198); K4 no (CPD dup_pct 0.0); K5 N/A (no proprietary runtime component) |

Flags: none (no proprietary families: OSM tiles, PVMBG WMS, open-source Valkey; Google Open Buildings is an open dataset; Gemini only a dev-time assistant)
Strength: All runtime MAGMA calls are in one client module (backend/app/magma_client.py), and one compose file starts the whole stack with its cache.
Weakness: No startup config validation (config.py has defaults for every field), no CI build/deploy, no dependency bot and no monitoring. A hand-run script (scripts/enrich_bogor_pvmbg.py:25,75) calls MAGMA outside the client, so S4 fails (BORDERLINE-S4-SCRIPT: with a dev-script exclusion it would be S4 yes and score 7).
Confidence: high   Not verified: whether the compose setup is what runs at the deploy domain (static review only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, S4:no>yes.
- Score now: **8** (M: -; P: S1,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
