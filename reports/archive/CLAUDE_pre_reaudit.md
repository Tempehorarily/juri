# CLAUDE.md — single source of truth (Juri Kode, aspect Implementasi, juror Toni)

> **Per-team scoring subagent?** Follow `tools/agent_prompt.md` only and stop reading here.

Project: scoring MAGMA API Hackathon 2026 submissions as **Juri Kode**. Toni scores **Implementasi** for every team. Do not write anything online, never run submitted code, never store demo logins. Scores are never written in this file: see `reports/scores.csv`.

## Read in this order
1. `AGENTS.md`: shared rules (limits, evidence, flags, report and CSV format).
2. `aspects/implementasi.md`: formula, facts fields, reading set, I1-I20, P1-P7, stack equivalents. **Section 10 lists every ruling.**
3. `aspects/checks.md`: regulation checks (for flags).
4. `tools/agent_prompt.md`: the exact per-team instructions, which hold the rulings in short form.
`aspects/api.md`, `keberlanjutan.md`, `dokumentasi.md` are drafts for other jurors. Do not score them.

## Decisions (do not re-ask)
- One juror scores one aspect for all teams, independently. Whole numbers 0-10. 0 only for a blank source URL or one still unreachable after one retry. Weights and the combined score come later.
- **Score = 5 + min(P, 5) - M**, limited to 1..10. M = proven mistakes (1 point each, once per team). P = practices with a `file:line` that was read.
- A mistake that overlaps another aspect is deducted here too. Within this aspect, one root cause counts once.
- Static review only; static tools via `nix-shell`, pinned, same command for every team. Latest commit as pulled. Output is local only (`reports/`). FIFO in sheet order.
- Rulings of 14 Dec 2026, all written into `aspects/implementasi.md` §10 and `tools/agent_prompt.md`:
  - I8 counts transitive runtime vulnerabilities, not dev-only ones.
  - I16 needs more than 800 scc code lines and at least 25% of the team's code in that language.
  - I17 excludes videos, docs PDFs and data files; built APKs and source zips count.
  - I18 covers only environment-specific values: not public endpoints, not allowlists, not overridable values.
  - I19 is checked per runtime part.
  - I20 includes an own module that is imported but missing.
  - I1 includes a real password hard-coded in client code.
  - I7 does not cover public MAGMA WMS tiles.
  - I13 is strict: a silent discard in data/API code counts even when deliberate.
  - P1 needs a limit on the general API (login-only does not count).
  - P2 needs headers in app code or in a deploy config that is actually used.
  - P4 accepts console logging together with a real central handler.
  - P5 needs real tests (5+ cases, 10+ assertions).
- UNLISTED (no point): `unwrap()`/`!!`/Dart `!`; AI-tool folders; docs that claim a clean scan.
- Proprietary services: flag `PROPRIETARY` only; the policy comes later. Disqualification is the committee's decision: raise `DISQUALIFY-REVIEW` with evidence.

## Rows and folders
- `source_code/<row>_<owner>__<repo>` (shallow git) or `<row>_drive` (Drive). `<row>` = original sheet row. **live_row = row** up to 15 and **row − 1** from 17 on (junk row 16 was deleted). There is no folder 16.
- Multi-part teams are one team: 66 (be/fe/mobile), 76 (FE+BE), 89, 103, 104 (two owners).
- Drive zips were extracted to `<folder>/<zipname>_extracted/` (25 → `25_drive/_extracted/`, 33 has a nested zip). `tools/teams_27plus.csv` lists the scan dirs.
- Special rows:
  - 7: odd team name; the app URL cell says "Juri Konten".
  - 17: sheet columns shifted.
  - 25: scored from the full zip in the team's own Drive folder.
  - 65: `clips.id` link resolved to the 66 repos.
  - 109: the Windows zip needed `chmod`.
- **Row 55** (Semar Muda, `github.com/williamu04/siagalawu`): 404. Keep `PENDING-SOURCE` with a blank score. Re-check once before the final pass: if still unreachable, give 0; if it works, fetch it to `source_code/55_williamu04__siagalawu` and score it.
- Team list: the CSV export `https://docs.google.com/spreadsheets/d/1ZrDuy4i0sft2Rsd3Iu1uvX2MEOUkEFXFqhRvd4adHcw/export?format=csv`. Keep only team, app URL, source URL and timestamp, in a scratch folder. Columns G and H hold logins: never copy them. More notes in `agent.md`.

## Tools
- `tools/run_tools.sh <dir> <slug>` runs gitleaks (2 MB cap, 300 s), scc, semgrep (ERROR only, `tools/semgrep-rules` @ `42b26ef1bb1f6335270e25cc27133deb16edd416`) and osv-scanner (offline). Run it inside `nix-shell -p gitleaks semgrep scc osv-scanner`.
- Batch runners: `tools/run_batch.sh <folder>...` and `tools/run_27plus.sh` (reads `tools/teams_27plus.csv`, skips folders already done). Use `run_in_background`, not `nohup`.
- `tools/summarize.py <slug>` (`python3 -I`, run from the project root) and `tools/survey.sh <dir>`.
- Hints only (read the line before using it as evidence): `tools/catches.sh` (I13), `tools/timeouts.sh` (I12), `tools/practices.sh`.
- `tools/check_facts.py <folder>...`: mechanical check that all keys are present, every yes has a `file:line`, and the score matches the formula.
- Versions: gitleaks 8.30.1, semgrep 1.180.0, scc 4.1.0, osv-scanner 2.7.0. Still to do: `reports/tools.json`.

## Workflow (per batch)
1. Tools first (background).
2. One general-purpose subagent per team, **at most 10 at a time**. Prompt: "Read and follow exactly: ROOT/tools/agent_prompt.md" plus TEAM, FOLDER, FOLDERS, SCAN_DIRS, ROW_ORIGINAL, LIVE_ROW, APP_URL, SOURCE_URL.
3. After each wave:
   - run `check_facts.py`;
   - open every yes for I1, I3, I4, I7 and I10 by hand, and every P1, P2 and P4;
   - update `reports/scores.csv`, sorted by row.
4. Double-score about 10% of teams with a fresh subagent and resolve every difference by reading the code. If a rule's wording changes, re-check that item on **all** teams.
5. A new ruling is applied to every team, never to only some. Archive old results in `reports/archive/` first.
6. Finish with the outlier review (`aspects/implementasi.md` §7) and the row 55 re-check. Toni pastes the score column into the sheet by hand.

## Status (14 Dec 2026)
- Folders 2-26 (24 teams): smoke test v3 done; summary in `reports/smoke_test_v3_2026-12-14.md`.
- **Smoke test v4 = folders 27-54 (28 teams, the second quarter)**, in waves of 10 (27-36, 37-46, 47-54), with 3 teams double-scored.
- Then: **last rule refinement** using rows 2-54 (half the data) as the smoke set. Re-score all of them under the final rules.
- Then: the full run on folders 56-109 with frozen rules, followed by the outlier review. Zips are extracted; tools for 27-109 are running (`reports/batch_27plus.log`).

## Lessons
- Grep is a hint, not evidence: names are reused, and config values may be unused.
- 25 parallel subagents hit the usage limit, so keep it to 10 per wave.
- Two runs can disagree on borderline items, so double-score a sample.
- Never put scores in a file that subagents load.

## Environment
- Drive downloads used `gdown` in a venv. The system `zstd` is broken: use `tar -czf`. The USB drive `/run/media/toni/BAROKAH/` is exFAT (no symlinks); a broken 4 KB `.tar.zst` there can be deleted.
- If anything here conflicts with Toni's newest instruction, follow Toni and update this file.
