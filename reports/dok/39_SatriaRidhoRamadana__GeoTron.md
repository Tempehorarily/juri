### AMBATRON (folder 39_SatriaRidhoRamadana__GeoTron)
Type: git   Parts: backend (Node/Express/SQLite), frontend (React+Vite+CesiumJS), 3d-visualization (React+TS+Cesium prototype)   Commit: 2f23bce 2026-12-13 22:32:56 +0700
Aspect: Dokumentasi
Team docs: backend/README.md, backend/docs/MAGMA-AUDIT.md, INTEGRATION_CONTRACT.md (frontend/ and 3d-visualization/ READMEs are unmodified Vite templates; no root README)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D1,D2,D3,D6,D9 | Q2,Q7 | 2 | D1: no doc states the problem or the app's main features (backend/README.md:3 describes only the backend); D2: frontend has no install/run steps (frontend/README.md is the Vite template); D3: VITE_CESIUM_ION_TOKEN read at frontend/src/components/map/CesiumMap.jsx:65 is in no template/doc (frontend/.env.example:2 has only VITE_API_BASE_URL); D6: no component list (0/12 deps); D9: no scan result. Q2: backend/README.md:30-52 endpoint table, params, example, response shape; Q7: backend/docs/MAGMA-AUDIT.md:99,102-108, backend/README.md:20-22,70 |

Score = 5 + 2 - 5 = 2.
Checked and clean: D4 (backend/README.md:3-22, MAGMA-AUDIT.md:78-88), D5 (INTEGRATION_CONTRACT.md:10-21, backend/README.md:7,56,62), D8 (all commands/paths/env names exist), D10 (Node >=22.5, port 8080, endpoint tables, meta shape, TTLs all match code), D11 (no placeholders; the one relative link resolves).
Flags: none
Strength: accurate backend README with a full own-API reference and an honest MAGMA audit/limitations section.   Weakness: no project-level README: frontend and 3D parts undocumented (no description, run steps, Cesium token), no component list, no scan.
Confidence: medium   Not verified: INTEGRATION_CONTRACT.md treated as a pre-build inter-module design spec; its stale status lines (:36-38 client-side filtering, :70-71 MapPanel slot to be replaced by CesiumJS, contradicted by frontend/src/services/events.js:59 and MapPanel.jsx:9) were not counted as D10. If Toni treats it as a current doc, D10 = yes and score 1. D5 borderline (frontend framework not named in team docs).
