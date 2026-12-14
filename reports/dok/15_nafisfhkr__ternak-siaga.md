### yang penting makan (folder 15_nafisfhkr__ternak-siaga)
Type: git   Parts: backend (FastAPI), frontend (Next.js)   Stack: Python 3.11 FastAPI/SQLAlchemy/OR-Tools + PostgreSQL; Next.js 15/React 19/Leaflet   Commit: 9a7c887 2026-12-13 19:14:59 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 (P=6, capped 5) | 8 | D10: docs/COMPLIANCE_AND_LICENSES.md:59 "OpenStreetMap tiles belum dipakai" vs frontend/src/components/EvacuationMapClient.tsx:56 (OSM tiles); COMPLIANCE:62 Vercel/Render "belum dipakai" vs README.md:10,70 (Vercel + Railway). D11: CONTRIBUTING.md:21 links docs/implementasi%20plan/phase0.2.md (gitignored, absent); docs/MAGMA_INTEGRATION_SPEC.md:5 + COMPLIANCE:131 cite docs/MAGMA OPEN API V2.pdf (gitignored, absent). Q1 PRD.md:199-219 Mermaid architecture; Q2 API_CONTRACT.md:114-482; Q3 README.md:68-91; Q4 PRD.md:150-180 user journeys; Q6 PRD.md:416-430 + README.md:93-108/CONTRIBUTING.md:79-83; Q7 README.md:112-117 |

D1-D6, D8, D9 no: README.md:1-3 (description), :33-51 (install/run both parts), .env.example + README.md:74-89 (config), MAGMA_INTEGRATION_SPEC.md (MAGMA use), README.md:19-27 (stack/architecture), COMPLIANCE:5-49 component list 18/19 deps complete (95%), all documented commands/paths/env names exist, COMPLIANCE:68-69 pip-audit + npm audit results. D7 HELD, Q5 DROPPED.

Flags: DOC-OUTSIDE-REPO (README.md:10 deploy URLs, MAGMA_INTEGRATION_SPEC.md:5 Postman link)
Unlisted: API_CONTRACT.md:7 and PRD.md:193 name Render as prod host (both labelled "Proposed", not checked for D10); docs point readers to AGENTS.md (AI-assistant file); docs/Peraturan_MAGMA_API_Hack_2026.md is a rules copy.
Strength: Very thorough README with concrete local, Compose and deployment steps, full env table, audit results, and a detailed API contract with diagrams.
Weakness: The compliance doc is stale (it says OSM and hosting are "not yet used"), and it references gitignored files (the MAGMA PDF and the phase0.2 report).
Confidence: medium   Not verified: whether Toni treats a self-dated audit record ("Phase 0.1", README.md:117 "merekam audit fase sebelumnya") as exempt from D10. If it is exempt, D10 is no and the score is 9. Q6's structure map is borderline (an ownership table) but does not change the score.


Updated 14 Dec 2026 (main session, targeted re-check after Toni's rulings): D10 → no. Both mismatches (docs/COMPLIANCE_AND_LICENSES.md:59,62) are in a doc that README.md:117 labels as a record of an earlier audit phase: not checked under the ruling of 14 Dec 2026. Other claims match.
