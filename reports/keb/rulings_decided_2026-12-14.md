# Keberlanjutan rulings decided by Toni (14 Dec 2026)

Applied 14 Dec 2026 (see the end of this file).

- R1 (S4): hand-run scripts (token helper, probe, data download) are ignored; judge only code the running app uses.
- R2 (S4): image/legend file downloads from MAGMA hosts are not API calls; ignored like map tiles.
- R4 (S4): a client split over several files counts as one module when all MAGMA calls are in those files and no other file calls MAGMA.
- R3 (S4): a server-side proxy of the public MAGMA WMS is ignored like map tiles (WMS is public: no app-id/secret/token, outside the /api/v2 quota), even if it attaches a token.
- R5 (S4): checked per team. Several parts with their own MAGMA clients = several clients = S4 no.
- R6 (S2): keep the line. One numbered migration in a migration tool folder (or one own framework migration) counts; a plain schema.sql or create_all at startup does not.
- R7 (S1): a one-service compose counts if that is the only server part; if the app uses a DB server, compose must start it AND connect the app to it (a DB behind an optional profile that the app is not wired to does not count).
- R8b (S3): a generic stop message counts (row 33 keeps yes). A fail-fast check only in hand-run scripts does not count (row 88 stays no; consistent with R1).
- R9 (S5): CI that builds an image and gates an automatic server-side pull/deploy counts (row 73 keeps yes).
- R11 (K1): K1 = lost RECORDS (accounts, reports, subscriptions, posts, uploads), judged in the part actually deployed live. A single in-memory flag or a log is not a record (row 75 K1 no; row 84 K1 no, live part uses KV; row 82 stays no).
- R8 (S3): S3 = yes when startup validation STOPS the app with a message on an invalid setting, even if every setting has a default (hand-written checks included). Rows 12, 86, 90 gain S3; 106 keeps it; re-check all teams.
- R12 (K2): not deducted when the same root cause is already Implementasi I20 (row 7 K2 no). A part never submitted cannot be judged: row 89 K2 = no (PARTIAL-SOURCE flag stays).
- R13 (K3): hard-coded levels shown WITHOUT a sample/archive/demo label, or stamped with the current time, = K3 even if only a fallback (row 109 K3 yes). Labelled fallbacks stay no.
- R14 (K4): hand-kept copies of data/mock files count like code (row 90 stays K4 yes).
- R15 (K4 tool): keep the standard JS lexer for everyone (no score change); note the limit in the summary; flag row 109's byte-identical unused copy of page.js for the committee.
- R16a (K5): counted if required AND no open-source alternative is mentioned ANYWHERE in the repo (Toni: "make sure ticked has no open source alternative mentioned anywhere"): Gmail SMTP with fixed host (98), Esri in one view only (47), Cloudflare KV used as cache (18). NOT counted: Esri used only as a label overlay on an open basemap (78 K5 no).
- R16b (K5): a free public non-open-source alternative clears K5 (row 2 BIG basemap, row 97 browser speech API). ML Kit inside a library is a platform SDK, not counted (row 60). A README listing "OpenStreetMap / CARTO" as sources is NOT a stated alternative (row 93 stays K5 yes).
- R10 (S7): keep both no (row 7 own counters JSON; row 84 platform traces in deploy config). S7 needs a real metrics/tracing/error-tracking integration.
- R16a check (main session): row 98 (Gmail) and row 18 (Cloudflare KV; docs/COMPONENTS.md:57 lists it as commercial) have no open-source alternative mentioned anywhere -> K5 stays. Row 47: OSM is mentioned (main 2D basemap, README:56/252; docs/COMPLIANCE_CHECKLIST.md:29) but not as a replacement for the Esri imagery in the 3D view -> asked Toni; pending clarification.
- R16a row 47 (Toni, after reading SlopeTerrain3D.jsx:21-35): Esri is only the flat 2D photo layer draped on open terrain tiles; OSM, a 2D layer of the same kind, is already used and named in the repo, so an open alternative exists -> K5 no (+1). General reading: a proprietary map layer is cleared when an open layer of the same kind is already used or named in the repo. Re-check all K5 teams with this reading (e.g. 12, 26, 58, 61, 93).

## Applied (14 Dec 2026)
All rulings above were applied to all 106 teams (see aspects/keberlanjutan.md §11). Open follow-up questions: reports/keb/rulings_open_2026-12-14.md.
