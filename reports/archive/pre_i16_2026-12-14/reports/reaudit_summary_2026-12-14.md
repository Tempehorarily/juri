# Re-audit under the final rules: rows 2-54 (52 teams), 14 Dec 2026

Toni chose a **targeted re-audit**: only I1, I13, P1, P2 and P4 were re-checked under the final rulings (aspects/implementasi.md section 10, v4 refinement). Every other item kept its earlier result. One fresh subagent per team (`tools/reaudit_prompt.md`), waves of at most 10; results in `reports/reaudit/`, merged by `tools/apply_reaudit.py`. Pre-re-audit state: `reports/archive/pre_reaudit_2026-12-14/`.

## Rulings applied
- I13 narrowed: only a swallow that hides a failure (user or API client gets empty/default/fake data as if real). Best-effort side work and optional enrichment excluded.
- P1, P2 and P4 count only in the part that runs the live app.
- I1: browser keys public by design are not I1; a real working demo login published in a README/docs is I1 (the safe channel was the Google Form).

## Effect
| | before | after |
|---|---|---|
| I13 (silent swallow) | 40 of 52 (77%) | 22 of 52 (42%) |
| I1 | 8 | 8 (row 39 out: public Cesium token; row 47 in: README demo login) |
| P1 | 17 | 17 (row 24 in: all own API routes limited, an earlier miss; row 51 out: limiter only in a non-deployed service) |
| P2 | 24 | 23 (row 31 out: headers only in the non-deployed Caddy setup) |
| P4 | 26 | 26 |
| Mean score | 5.54 | 5.87 |

Distribution after: 1:4 2:2 3:5 4:6 5:5 6:5 7:9 8:7 9:6 10:3

19 scores changed: 7 (7->6), 15 (6->7), 20 (7->8), 23 (7->8), 24 (5->7), 27 (5->6), 32 (4->5), 33 (8->9), 37 (6->7), 38 (7->8), 39 (4->6), 45 (6->7), 46 (7->8), 47 (5->4), 48 (6->7), 49 (2->3), 51 (5->6), 52 (8->9), 53 (7->8).

## Checks by the main session
- `check_facts.py` passes on all 52.
- Read by hand: row 7 I13 new yes (fake 'pending verification' helper profile on any API failure, http_api_client.dart:340-350), confirmed; row 10 I13 subagent yes **overridden to no** (optional location/shelter enrichment in the offline bundle, never sent by the live frontend); row 24 P1 new yes (routes/web.php:11-15, all three own API routes limited), confirmed; row 34 I13 (risk summary claims data_completeness 1.0 while the weather call always fails), confirmed; row 47 I1 new yes (README demo login for the jury), confirmed without copying the value.
- Flags: CRITICAL-SECURITY removed from row 39 and added to row 47. Rows 8, 28, 30, 32 have I3/I10 without that flag from the earlier run; left as they were (outside the re-audit scope).
- Each team report `reports/<folder>.md` has a "Re-audit 14 Dec 2026" section appended; it overrides the older text above it.
