# Smoke test v4: folders 27-54 (28 teams), 14 Dec 2026

Same `tools/agent_prompt.md` as v3 (all rulings of 14 Dec). Waves of up to 10 subagents. `check_facts.py` passes on all 28. Every yes for I1, I3, I4, I7 and I10, and every P1, P2 and P4, was opened by hand. Scores are in `reports/scores.csv` (52 teams now, rows 2-54 without 16 and 55).

## Double scoring (fresh subagent, outputs in reports/double/)
| Row | Run A | Run B | Difference |
|---|---|---|---|
| 29 | 6 | 6 | none |
| 37 | 6 | 6 | none (flags only) |
| 31 | 4 | 3 | I5: B counts unchecked WMS proxy params (feature-info/route.ts:11-18); A does not. Kept A pending the refinement. |

## Corrections made by the main session
- Row 38: I3 line reference corrected to routes_auth.py:55-60.
- Row 46: the team name in the task block was wrong; corrected before the report was written.
- check_facts.py: accepts dotfile:line (.env:4).

## Distribution, rows 2-54 (52 teams)
1:4  2:3  3:4  4:7  5:8  6:5  7:10  8:4  9:4  10:3
I13 fires in 40 of 52 teams (77%), above the 70% threshold of §7.

## Borderline notes for the last refinement
- Row 31 double-score: I5 differs (A no, B yes). feature-info/route.ts:18 checks layers with a regex and bbox non-empty; width/height/srs/x/y go URL-encoded via searchParams.set to the fixed MAGMA WMS host. Kept A (no): the passthrough values go to one fixed upstream, the risky field is checked, and the other routes validate. Question for refinement: should forwarded proxy params with no checks count as I5?
- Row 31 flags: B adds PROPRIETARY, A had NO-HISTORY (flags only, no score effect).
- Row 30 I10: semgrep defused-xml on MAGMA upstream XML (not user input). Borderline.
- Row 39 I1: Cesium Ion token in a committed frontend/.env (a public-by-design browser token?). Borderline.
- Row 43: I7 for direct MAGMA API calls from the browser with no credentials; the CRITICAL-SECURITY flag is too strong.
- Row 40 P4: framework handler configured plus sparse logging. Borderline.
- Row 45 P1: 4 of 5 endpoints limited. Borderline.
- Row 49 I1: hard-coded officer passcodes in the server route, also printed in the error message (route.ts:63,69). Confirmed.
- Row 48 I1: demo login (email + password) written in README.md:139-140, not in code. The current I1 ruling covers a "real password hard-coded in client code" (row 36 = demo-fill button in the UI). Does a README demo login count as I1? Same question for the demo logins the committee asked for in sheet columns G/H (teams were asked to provide them).
- Row 54 I1: .env tracked in git (.gitignore has '/env' instead of '.env'), with MAGMA_SECRET_KEY, FCM_PRIVATE_KEY and more. Confirmed (names only, values not read).
- check_facts.py: the regex now accepts dotfile:line (.env:4).
- Row 51 P1: the general rate limit is in lensa/app/main.py:38-53 (/api/ and /feed/). The Railway deploy (railway.json -> Dockerfile.railway) runs backend/app, which limits only login (admin.py:121-123). The root Dockerfile and docker-compose run lensa. Question: must P1 be on the deployed service (like P2 "actually used")? If yes, row 51 loses P1 but stays at 5 (P=7 is capped at 5).
- Row 29 double-score: identical (6, same M and P). Agreement.
