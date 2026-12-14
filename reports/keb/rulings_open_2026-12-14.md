# Keberlanjutan: questions after the re-check (14 Dec 2026) — ANSWERED

**Toni's answers (14 Dec 2026), applied to all teams:** Q-A strict (rows 37, 107 lose S4); Q-B clear all (rows 12, 64, 89, 92, 104, plus 24 and 65 which have the same seed-before-live shape, lose K3); Q-C keep no S4 (88, 91, 106); Q-D later map-layer rule wins (row 93 K5 no); Q-E R8 as written. After: mean 6.70, range 4-10.

---


All 16 rulings are applied to all 106 teams. The scores are **provisional** until these questions are answered.
Do **not** paste `reports/keb/paste_column.txt` yet.

**Scale of the change.** R13 (unlabelled fallback levels count) was decided on the example "row 109 −1". It actually added K3 to **21 teams**: 2, 8, 12, 24, 28, 30, 34, 43, 56, 64, 65, 66, 75, 78, 88, 89, 90, 92, 104, 108, 109. I checked the code for most of them and read the cited evidence for the rest (30, 64, 75, 89, 90, 104). If that is more than you intended, say so and I will narrow R13.

Overall (computed against the pre-ruling archive): mean 6.65 (was 6.41), range 4–10; 37 teams up, 15 down (2, 8, 24, 28, 43, 53, 56, 65, 66, 88, 89, 92, 106, 108, 109).

Each question lists its rows and what each answer does. The current scores use the option marked **(now)**.

## Q-A. S4: a MAGMA call from a module that is not the MAGMA client

R4: a client split over several files counts as one module "if no one else calls MAGMA". The open point is what counts as "the client".

| Row | Files that call MAGMA | Now (score) |
|---|---|---|
| 22 | `ingestion/magmaV2Client.ts`, `ingestion/magmaPublicClient.ts` (two MAGMA-named clients) | yes (8) |
| 27 | `magma.mjs`, `magma-public.mjs` (two MAGMA-named modules) | yes (6) |
| 37 | `magma.rs`, `magma_auth.rs` **and `krb.rs`** (hazard-zone module, own request) | yes (8) |
| 107 | `magma-client.ts`, `magma-extended.ts` **and `national-location.ts`** (location module, own request) | yes (7) |
| 23 | `magma.mjs` **and `hazard.mjs`** (hazard module, own request) | no (6) |
| 25 | `magma-client.ts` **and `cap-feed.ts`, `route-zoning.ts`** (own requests) | no (5) |
| 54 | `magma/client.ts` **and `kentong-api.ts`** (own requests) | no (6) |
| 86 | `internal/magma/` **and `internal/geo/mylocation.go`** (own request) | no (8) |

- **T (strict, recommended):** every MAGMA request must go out from MAGMA code: files named for MAGMA, a `magma/` folder, or one shared MAGMA request function. A domain module (hazard, geo, KRB, location, feed) that builds its own MAGMA request counts as another caller. Effect: 37 8→7, 107 7→6, and nothing else. I checked all 24 teams that gained S4 under R4: the rest use MAGMA-named files or folders, or one shared MAGMA fetch function (row 105). The only edge case is row 30, whose login lives in `core/token_vault.py`, used only by the MAGMA module; I would keep it yes.
- **L (lenient):** any library module counts as part of the client; only route handlers, jobs or UI calling MAGMA break it. Effect: 23 6→7, 25 5→6, 54 6→7, 86 8→9.

Rows 69 (`jobs.ts`) and 77 (route handlers) make direct calls, so they are S4 = no under either reading.

## Q-B. K3: levels shown only in default mock or seed mode

R13 says unlabelled levels count "even in a default mock mode". In these rows the hard-coded levels appear only when the team has not set up live access:

| Row | Situation | Now (score) |
|---|---|---|
| 92 | Mock is the default, but **production startup refuses mock** (`backend/app/__init__.py:119-123`). Live users cannot see it. | K3 yes (6) |
| 12 | The seed is run by hand; the live VPS sync overwrites it once configured | K3 yes (8) |
| 64 | Backend defaults to fixture mode; the docs say to switch to live after testing | K3 yes (9) |
| 89 | Demo fallback only when `BACKEND_URL` is empty (the documented default sets it) | K3 yes (4) |
| 104 | Frontend mock is on by default; the operator screen titles it "Status resmi (MAGMA)" | K3 yes (5) |

- **Keep all yes (now).**
- **Clear only row 92:** a code guard that blocks mock in production clears K3. Effect: 92 +1.
- **Clear all five:** count only what the live deploy shows. Effect: +1 each.

## Q-C. S4 when only hand-run scripts or CLI commands call MAGMA

Under R1, hand-run scripts are ignored. These rows have one clean MAGMA client, but only a refresh script, an ingest script or an admin CLI uses it. The running app just reads stored data.

| Row | Who calls the client | Now (score) |
|---|---|---|
| 88 | refresh scripts `src/export_data.py` and others | S4 no (4) |
| 91 | ingest script `backend/app/ingest/seed.py` | S4 no (7) |
| 106 | admin CLI `apps/server/src/cli/magma.ts` | S4 no (6) |

- **No S4 (now):** the running app makes no MAGMA call.
- **Give S4** when one client module exists, even if only scripts use it. Effect: rows 88, 91 and 106 +1 each.

Rows 41, 70 and 89 have no MAGMA client at all, so they get no S4 under either answer.

## Q-D. Row 93 conflicts with your earlier answer

Under R16b you said row 93 keeps K5, because its README listing "OpenStreetMap / CARTO" is not a stated alternative. Your later row 47 rule (an open map layer used in the app clears a proprietary map layer) clears it: the app itself fetches OpenStreetMap tiles (`src/app/api/poster/map-tile/route.ts:29`).

- **Cleared, K5 no (now, score 7).** This is consistent with row 12, which was cleared on weaker grounds (only a doc naming OSM).
- **Keep K5 yes (score 6)**, as in your earlier answer.

## Q-E. (Confirmation only) S3 from plain typed settings

R8 says typed or validated settings count and plain `int()` casts do not. So rows 30, 50, 80 and 85 get S3 only from a pydantic `BaseSettings` with plain int/bool fields built at startup, while row 51 (plain `int()` casts) does not. This applies R8 as written; tell me only if you meant something stricter.

## Note (no answer needed unless you want a change)

S4 now fires for 90 of 106 teams, so it hardly separates teams. In Dokumentasi you dropped Q5 for the same reason. Tell me if you want S4 dropped.

## Borderline calls I made (for a hand-check)

| Row | Item | Call | Reason |
|---|---|---|---|
| 12 | K5 | no | CARTO cleared by a TASKS doc naming OpenStreetMap |
| 22 | K3 | no | "Mode Offline · Geofence Lokal Aktif" accepted as a label |
| 24 | K3 | yes | The main card has a "MODE DEMO / CACHE" badge, but the map popup and the nearest-volcano list show the seeded level unlabelled |
| 35 | K3 | yes | The sample label sits only in the sidebar, which is hidden on mobile |
| 61 | K5 | no | CARTO cleared by OSM tiles used in a hand-run analysis script ("mentioned anywhere") |
| 75 | S3 | yes | One check (MAGMA URL must be https) throws at startup |
| 88 | K3 | yes | The snapshot is labelled only "status resmi saat data diambil" with the file date |
| 90 | K3 | yes | One narrow partial-failure path; Implementasi already flagged the same path under I13 |
| 93 | K5 | no | The RainViewer overlay was judged optional (user toggle, failure caught) |
| 105 | K1 | no | Push subscriptions in local JSON; live backend target not in the repo |
