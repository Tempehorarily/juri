# Keberlanjutan: rulings needed after the full run (14 Dec 2026)

All 106 teams are scored under v1 (row 55 = 0). The draft is `reports/keb/scores.csv`, built by `python3 -I tools/keb_build_scores.py`: mean 6.41, range 3-10. These scores are from **before** the rulings below.

After the rulings, I will:
1. archive `reports/keb/` to `reports/keb/archive/pre_rulings_2026-12-14/`;
2. re-check each ruled item on **all** teams, not only the tagged ones (rows 2-33 were scored before the tags existed);
3. rebuild the scores, then run the double scoring.

"+1" or "−1" means that team's score changes if you pick the reading that is not the current default.

## S4: one MAGMA client module (the largest effect)

**R1. Hand-run scripts.** A dev or probe script, run by hand, calls MAGMA outside the client (token helper, fixture capture, data prep). Does it break S4?
- Current reading: yes, it breaks S4.
- Gain +1 if scripts are excluded: 10, 22, 31, 46, 48, 50, 58, 59, 62, 80, 91, 104.
- Row 96 has no score change (P is already 5).
- Inconsistent: row 74 got S4 yes despite such scripts, so it gets −1 if scripts count.
- Precedent: Implementasi I12 excluded a manual token helper run by hand.

**R2. Direct image or legend downloads from MAGMA hosts** (camera photos, helicorder images, VAR photos, legend PNGs) outside the client.
- Current state is inconsistent.
- Counted as not an API call (S4 yes): 45, 64, 65, 76, 79, 87, 88, 102.
- Counted against S4: 20.
- Choose one reading.

**R3. Server-side proxy of the MAGMA WMS outside the client.**
- Row 95 got S4 no (the proxy sends the Bearer token).
- 59, 60, 62 and 79 ignored it as tiles (S4 yes).
- Row 95 gets +1 if ignored.

**R4. A client split over several files.** For example, auth and data in sibling files, or a `magma_*.py` family.
- Yes: 19 and 36 (judged one module).
- No: 27, 29, 30, 71, 97, 105.
- Option: count it as one module when no other file calls MAGMA. That gives +1 for 27, 29, 30, 71, and possibly 97 and 105.

**R5. Multi-part teams.** Row 66 has backend, web and mobile, each with its own client.
- Choose whether S4 is checked per part (row 66 gets +1) or per team (now).

## S2: versioned migrations

**R6. A single schema file.**
- Accepted now: one numbered migration file in a migration folder, or one own framework migration. Rows 5, 22, 37, 40, 45, 93.
- Not accepted now: one `schema.sql` or `create_all` run at start. Rows 25, 34, 39, 42, 51, 52, 56, 59, 62, 67, 69, 70, 71, 73, 76, 80, 86, 87, 92, 94, 98, 101, 106.
- Weakest accepted case: row 40, a single migration that only adds `users.is_admin`.
- Choose whether to keep this line or require at least 2 versioned migrations. Stricter costs −1 for 5, 22, 40, 93 and maybe 37 and 45.

## S1, S3, S5, S7

**R7. A compose file with one service.**
- Yes: 11, 23, 53, 87.
- No: 44, 58, 67 (for other reasons as well).
- Row 53 is the weakest: the database is behind a profile and the backend is not wired to it (runs in simulation mode).

**R8. S3 when no setting is required** (the schema validates types or format, but everything has a default).
- Inconsistent: row 106 yes; rows 12, 86, 90 no.
- Also:
  - row 33: generic stop message, now yes;
  - row 88: fail-fast only in hand-run scripts, now no;
  - rows 6 and 7: a single required secret, now yes.

**R9. S5 when CI builds an image but does not push or upload it.**
- Row 73 is yes now; the server pulls after CI passes. −1 if a stored artefact is required.

**R10. S7 borderline cases.**
- Row 7: three in-process counters as JSON. Row 84: Cloudflare traces enabled in deploy config.
- Both are no now.

## K1, K2, K3

**R11. K1 scope.**
- Small in-memory operator state: row 75 yes (one "broadcast to all" flag); row 27 no (drill confirmations); row 82 no (broadcast history log).
- Row 84: data is lost only on the non-live part (Render server); the live Worker uses KV. −1 → +1 if only the live part counts.
- Row 105: the only deploy config is Vercel, but `api/dispatch.js` is missing.

**R12. K2 when the model or schema folder was gitignored or never submitted.**
- Row 7 is K2 yes, and it is the same root cause as Implementasi I20.
- Row 89 is UNVERIFIABLE (backend not submitted).
- The low-overlap rule suggests row 7 K2 = no (+1).

**R13. K3 for hard-coded statuses shown with no token, or used as the default fallback.**
- Row 58 yes (the widget always shows SIAGA, and so does the map with no token).
- Row 63 no (default mode is mock, labelled).
- Row 109 no (served when credentials are unset, stamped with the current time).
- Row 66 no (labelled demo session).
- Choose whether a fallback stamped with the current time counts (row 109 −1).

## K4, K5

**R14. K4 on hand-kept data copies.**
- Row 90 is 2.8%, mostly backend `fallbackSummaries.ts` = mobile `mockMagmaData.ts`, plus copied types.
- +1 if data or mock files are excluded.

**R15. K4: CPD's JavaScript lexer misses duplicates.** Rows 77, 99 and 109 are the cases found so far; the all-team comparison is in the section below.
- 17 teams have JS files the standard lexer skipped.
- Re-reading the same JS with the TypeScript lexer also finds duplicates the standard lexer missed in files it did read. So the two lexers are not the same measure.
- Row 109 has an unused, byte-identical 521-line copy of `page.js` that the standard lexer skipped (0.0%; 51.5% with the TypeScript lexer).
- Official numbers stay on the standard lexer for now.
- All-team comparison (TypeScript lexer over every team's JS; results in scratch, not official). Mean dup_pct goes from 1.19 to 1.85, and K4 changes for 4 teams:
  - row 109: 0.0% → 51.5% (unused copy of `page.js`);
  - row 77: 0.0% → 3.8% (copies across its own ingest/seed/sync scripts);
  - row 99: 0.0% → 2.5% (auth and detail page code repeated);
  - row 45: 1.9% → 2.1%.
- Options:
  - (a) keep the standard lexer for everyone (no change);
  - (b) use the TypeScript lexer for all JS (−1 for 109, 77, 99, 45; your 2% line was chosen on the standard distribution);
  - (c) standard lexer, but count a byte-identical own copy found by hand (row 109 only).

**R16. K5 borderline cases.**
- Public alternatives that are not open source, accepted now as alternatives: row 2 (BIG Rupabumi government basemap), row 97 (browser Web Speech API).
- A store used only as a cache, counted now: row 18 (Cloudflare KV; row 58 is yes anyway).
- Esri used only as a label overlay, with an open basemap: row 78, counted now (+1 if not).
- Esri used in one view only (3D terrain preview): row 47, counted now.
- Gmail SMTP with the host fixed in code (registration OTP): row 98, counted now (+1 if not).
- Google ML Kit inside a scanner library: row 60, treated as a platform SDK (−1 if counted).
- README lists "OpenStreetMap / CARTO" but doesn't say OSM replaces CARTO: row 93, counted now.

## Tool changes during the run (already applied to all teams)

- **Rust** added to the CPD languages (rows 5, 21, 37 and 60 rerun; K4 unchanged).
- **Generated files skipped:** files with a "Code generated … DO NOT EDIT" header (row 96; 2.3% → 1.4%).
- **Build/sync-script copies excluded** through `tools/keb_cpd_excludes.csv`: row 68 (2.2% → 0.5%) and row 94 (9.0% → 1.1%).
- **Not measured:** C# (row 79, about 770 lines) and C++ (rows 19 and 103, under 900 lines). Both are too small to cross 2%.
