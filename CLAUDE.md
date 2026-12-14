# CLAUDE.md — single source of truth (Juri Kode, aspect Implementasi, juror Toni)

> **Per-team scoring subagent?** Follow `tools/agent_prompt.md` only and stop reading here.

Project: scoring MAGMA API Hackathon 2026 submissions as **Juri Kode**. Toni scores **Implementasi** for every team. Do not write anything online, never run submitted code, never store demo logins. Scores are never written in this file: see `reports/scores.csv`.

## Read in this order
1. `AGENTS.md`: shared rules (limits, evidence, flags, report and CSV format).
2. `aspects/implementasi.md`: formula, facts fields, reading set, I1-I20, P1-P7, stack equivalents. **Section 10 lists every ruling.**
3. `aspects/checks.md`: regulation checks (for flags).
4. `tools/agent_prompt.md`: the exact per-team instructions, which hold the rulings in short form.
API MAGMA is scored by another juror, not Toni: no rules here, do not score it (draft removed 14 Dec 2026, in git history). Keberlanjutan: see the NEXT ASPECT block below.

## NEXT ASPECT: Keberlanjutan (decided by Toni, 14 Dec 2026)
- Dokumentasi is finished (only the paste is left); keep its rules and outputs frozen like Implementasi.
- Toni now also scores **Keberlanjutan** (sheet column "Nila Keberlanjutan"). v1 in `aspects/keberlanjutan.md`, prompt `tools/keb_agent_prompt.md`, checker `tools/keb_check_facts.py`, task blocks `tools/keb_task_block.py`, team list `tools/keb_teams.csv` (all 106 teams, scan dirs; row 55 = 0). Outputs `reports/keb/`.
  - Score = 5 + min(P, 5) − M; mistakes K1-K5, practices S1-S7.
  - **Low overlap** with Implementasi/Dokumentasi: nothing already scored there is checked again (no I18/I2/I15/I16/I19/I20, no docs, no licence, no logging/health/test CI).
  - K4 duplication uses PMD CPD (new pinned tool: `nix-shell -p pmd`, `tools/keb_cpd.sh`, `tools/keb_cpd_all.sh`, `tools/keb_cpd_summary.py`); setting A: 100 tokens, dup_pct ≥ 2% (Toni); a copy made by a build/sync script in the repo does not count.
  - K5 proprietary components: runtime services only (not hosting, not public data APIs), per product family, counted once per team; cleared if optional in code, OSS alternative wired in code, or an OSS alternative named for that component in the in-repo source (Toni chose reading A).
  - CPD done for all 106 teams (`reports/keb/cpd/`). Tool changes during the run, all teams: Rust added; files with a "Code generated ... DO NOT EDIT" header skipped; build/sync-script copies (rows 68, 78, 94) excluded per team via `tools/keb_cpd_excludes.csv` (read by `tools/keb_cpd_all.sh`).
  - Full run v1 **done** (all 106 teams; Toni said "just smoke test all of it"). Draft `reports/keb/scores.csv` via `python3 -I tools/keb_build_scores.py` (mean 6.41, range 3-10, before rulings). Borderline log `reports/keb/review_notes.txt`.
  - Rulings R1-R16 decided by Toni and **applied to all 106 teams** (14 Dec 2026): targeted re-check of S1, S3, S4, K1, K3, K5 (`tools/keb_recheck_prompt.md` → `reports/keb/recheck/`, merged by `tools/keb_apply_recheck.py`); K2 (rows 7, 89) and K4 (row 107 rerun without vendored MapLibre) applied directly. Archive `reports/keb/archive/pre_rulings_2026-12-14/`. Wording in `aspects/keberlanjutan.md` §11 and `tools/keb_agent_prompt.md`.
  - Toni answered the follow-up questions Q-A..Q-E (`reports/keb/rulings_open_2026-12-14.md`, wording in §11) and they are applied to all teams: S4 strict on domain modules (37, 107), K3 counts only what the live deploy shows (12, 24, 64, 65, 89, 92, 104 cleared), no S4 when only scripts call MAGMA (88, 91, 106), row 93 K5 cleared.
  - Double scoring done (rows 2, 19, 30, 47, 64, 75, 86, 92, 98, 107; `reports/keb/double/`): 8 of 10 identical scores; row 75 kept run A, row 107 6→5 (inline K3 fallback; sweep of all K3=no teams found no other). Archive `reports/keb/archive/pre_double_2026-12-14/`.
  - **Final:** mean 6.69, range 4-10 (`reports/keb/full_run_2026-12-14.md`). Next: Toni pastes `reports/keb/paste_column.txt` (rebuild: `python3 -I tools/keb_paste_column.py`).
  - CPD's JS lexer misses duplicates (rows 77, 99, 109); Toni ruled R15: keep the standard lexer, note it for the committee (row 109 has a byte-identical unused copy of page.js).

## PREVIOUS ASPECT: Dokumentasi (decided by Toni, 14 Dec 2026)
- Implementasi is **finished and frozen**. Do not change its rules, facts, `reports/scores.csv` or `tools/agent_prompt.md`.
- Toni now also scores **Dokumentasi** (sheet column "Nilai dokumentasi"). Model and items **decided 14 Dec 2026**, written in `aspects/dokumentasi.md` (v1) and `tools/dok_agent_prompt.md`; checker `tools/dok_check_facts.py`.
  - Score = 5 + min(P, 5) − M; mistakes D1-D9, practices Q1-Q7. D7 (AI disclosure) is **held**, not scored.
  - Each missing required content item counts separately (no root-cause collapse for a missing README).
  - Only docs inside the submitted source count; outside links are not followed (flag DOC-OUTSIDE-REPO).
  - D6 component list: name, version, source, licence covering ≥50% of direct runtime deps (tune after calibration).
  - Indonesian = English. No licence file for the team's own project is required or rewarded.
  - Smoke test (rows 2-6) and wave 1 (rows 2-17) done; rulings since: D2 needs no runtime version; AI-assistant files are not docs; **v2**: D10 factual inaccuracy and D11 unfinished docs added, Q5 dropped (fired for all teams). Archives in `reports/dok/archive/`.
  - First quarter (rows 2-27, 25 teams) done under v2 + rulings of 14 Dec (generated files not D8; D6 strict incl. source column; phase-record docs not checked for D10/D11; a placeholder standing for a content item counts once). Mean 6.96, range 1-10. `reports/dok/scores.csv`.
  - Full run **done** (rows 2-109, 107 teams; row 55 = 0): mean 6.18, range 1-10. Hand-check, extremes and double scoring (10 teams, 9 identical, row 70 kept run A) done; summary `reports/dok/full_run_2026-12-14.md`. Paste column: `python3 -I tools/dok_paste_column.py` → `reports/dok/paste_column.txt`.
  - Toni's rulings after the full run (all in `aspects/dokumentasi.md` §10): D6 source stated once counts; D9 raw output in `docs/` counts, loose root file does not; AI-disclosure docs are not checked for D10/D11 (rows 42, 79, 107 +1; mean 6.18); D7 stays held; D6 threshold stays. Next: Toni pastes `reports/dok/paste_column.txt`.
- Reuse the Implementasi machinery and lessons, with separate files: a `dok_` prefix (e.g. `tools/dok_agent_prompt.md`, `reports/dok/facts/`, `reports/dok/scores.csv`), the same team list, scan dirs (`i16_dirs`-style list rebuilt from `reports/scores.csv` folder column + `tools/teams_27plus.csv`), row mapping, waves of ≤10 subagents, double scoring, archive before any ruling change.
- Dokumentasi facts may cite Implementasi facts only as a map (e.g. which part is deployed), never copy scores.

## Decisions (do not re-ask)
- One juror scores one aspect for all teams, independently. Whole numbers 0-10. 0 only for a blank source URL or one still unreachable after one retry. Weights and the combined score come later.
- **Score = 5 + min(P, 5) - M**, limited to 1..10. M = proven mistakes (1 point each, once per team). P = practices with a `file:line` that was read.
- A mistake that overlaps another aspect is deducted here too. Within this aspect, one root cause counts once.
- Static review only; static tools via `nix-shell`, pinned, same command for every team. Latest commit as pulled. Output is local only (`reports/`). FIFO in sheet order.
- Rulings of 14 Dec 2026, all written into `aspects/implementasi.md` §10 and `tools/agent_prompt.md`:
  - I8 counts transitive runtime vulnerabilities, not dev-only ones.
  - I16 needs one own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. The 25% is the language's share, not the file's (clarified after the full run; applied to all teams with `scc --by-file`).
  - I17 excludes videos, docs PDFs and data files; built APKs and source zips count.
  - I18 covers only environment-specific values: not public endpoints, not allowlists, not overridable values.
  - I19 is checked per runtime part.
  - I20 includes an own module that is imported but missing.
  - I12 is strict (after top-team double scoring): any own call to an external service with no timeout, rare/fallback/optional included; a manual token helper run by hand is excluded; a tile/CDN pass-through in a service worker or per-tile map protocol is NOT I12, but a loader the feature awaits (DEM, offline package, model download) is (Toni ruling).
  - I1 includes a real password hard-coded in client code, and a real working demo login published in a README/docs (the safe channel was the Google Form). Browser keys that are public by design (map tiles, Cesium, Mapbox `pk.`, Firebase web config) are not I1. (v4 refinement)
  - I7 does not cover public MAGMA WMS tiles.
  - I13 (narrowed in the v4 refinement): only a swallow that hides a failure, so the user or API client gets empty/default/fake data as if it were real. Best-effort side work is not I13. A yes cites the catch line and the line where the result reaches the user.
  - P1 needs a limit on the general API (login-only does not count).
  - P2 needs headers in app code or in a deploy config that is actually used.
  - P4 accepts console logging together with a real central handler.
  - P1, P2 and P4 count only in the part that runs the live app (deploy config named in the evidence; with no deploy config, any wired-up runnable part). (v4 refinement)
  - Severity is never weighted: every mistake is 1 point. A severe one gets a flag for the committee, not an extra deduction.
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
- **Row 55** (Semar Muda, `github.com/williamu04/siagalawu`): 404, re-checked once on 14 Dec 2026, still unreachable, so it scores 0 (flag SOURCE-UNREACHABLE).
- Team list: the CSV export `https://docs.google.com/spreadsheets/d/1ZrDuy4i0sft2Rsd3Iu1uvX2MEOUkEFXFqhRvd4adHcw/export?format=csv`. Keep only team, app URL, source URL and timestamp, in a scratch folder. Columns G and H hold logins: never copy them. More notes in `agent.md`.

## Tools
- `tools/run_tools.sh <dir> <slug>` runs gitleaks (2 MB cap, 300 s), scc, semgrep (ERROR only, `tools/semgrep-rules` @ `42b26ef1bb1f6335270e25cc27133deb16edd416`) and osv-scanner (offline). Run it inside `nix-shell -p gitleaks semgrep scc osv-scanner`.
- Batch runners: `tools/run_batch.sh <folder>...` and `tools/run_27plus.sh` (reads `tools/teams_27plus.csv`, skips folders already done). Use `run_in_background`, not `nohup`.
- `tools/summarize.py <slug>` (`python3 -I`, run from the project root) and `tools/survey.sh <dir>`.
- Hints only (read the line before using it as evidence): `tools/catches.sh` (I13), `tools/timeouts.sh` (I12), `tools/practices.sh`.
- `tools/reaudit_prompt.md` + `tools/apply_reaudit.py <folder>...`: re-check only I1, I13, P1, P2, P4 under the final rules and merge them into facts and scores.csv.
- `tools/check_facts.py <folder>...`: mechanical check that all keys are present, every yes has a `file:line`, and the score matches the formula.
- Versions: gitleaks 8.30.1, semgrep 1.180.0, scc 4.1.0, osv-scanner 2.7.0 (recorded in `reports/tools.json`).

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
- Smoke test v4 = folders 27-54 (28 teams): done; summary in `reports/smoke_test_v4_2026-12-14.md`. Double-scored rows 29, 37 (identical) and 31 (one I5 difference, kept run A).
- Last rule refinement: decided (rulings above, marked v4). Rules are now **frozen**. Applying them to rows 2-54 by a **targeted re-audit** of I1, I13, P1, P2 and P4 only (`tools/reaudit_prompt.md`, outputs `reports/reaudit/`, merged by `tools/apply_reaudit.py`). Pre-re-audit state is archived in `reports/archive/pre_reaudit_2026-12-14/`.
- Re-audit of rows 2-54: **done** (`reports/reaudit_summary_2026-12-14.md`). I13 now fires in 42% of teams (was 77%); 19 scores changed; mean 5.87.
- Full run on folders 56-109 (54 teams, frozen rules): **done** (`reports/full_run_v5_2026-12-14.md`). Hand-check changes: row 67 3→2 (single-route header is not P2). Double-scored 57, 63, 74, 91, 95, 106: same final score in all six (row 91 I18 difference resolved by the public-endpoint ruling).
- Row 55 re-checked 14 Dec 2026: still 404, so it scores **0** (`reports/55_williamu04__siagalawu.md`).
- `reports/scores.csv` is complete: 107 teams (rows 2-109, no 16), cross-checked against every facts file. `reports/tools.json` is written.
- Outlier review done. Open question for Toni: small apps (about 1k lines) can score the same as about 80k-line apps, because the checklist counts mistakes, not mistakes per amount of code. No score has been changed for this.
- First-half consistency check (rows 11, 24, 26, 39, 47) done: row 11 10→8. It exposed two readings of I16; Toni ruled language share ≥25%, and this was applied to all teams (23 gained I16; archive `reports/archive/pre_i16_2026-12-14/`). Mean is now 5.58; I16 fires in 71% of teams.
- Top-team double scoring done (all 9s and 10s): row 13 9→8 (I12), row 59 9→10 (I13 not proven). That exposed uneven I12 calls; Toni ruled **I12 strict**, and I12 was re-audited for all 106 teams (`tools/i12_prompt.md`, `reports/i12/`, `tools/apply_i12.py`, archive `reports/archive/pre_i12_2026-12-14/`). Toni then ruled tile pass-through (service worker / per-tile map protocol) is not I12; awaited loaders are. Net sweep effect: rows 9 9→8, 72 7→6, 92 8→7.
- Committee note written: `reports/committee_note_2026-12-14.md` (DISQUALIFY-REVIEW, CRITICAL-SECURITY, MOCK-DATA, partial source, PROPRIETARY list).
- Paste column: `python3 -I tools/paste_column.py` writes `reports/paste_column.txt` (sheet rows 2..108) and `reports/paste_check.tsv`. Rerun it after any score change.
- Next: Toni pastes `reports/paste_column.txt` into the sheet by hand.

## Lessons
- Grep is a hint, not evidence: names are reused, and config values may be unused.
- 25 parallel subagents hit the usage limit, so keep it to 10 per wave.
- Two runs can disagree on borderline items, so double-score a sample.
- Never put scores in a file that subagents load.

## Environment
- Drive downloads used `gdown` in a venv. The system `zstd` is broken: use `tar -czf`. The USB drive `/run/media/toni/BAROKAH/` is exFAT (no symlinks); a broken 4 KB `.tar.zst` there can be deleted.
- If anything here conflicts with Toni's newest instruction, follow Toni and update this file.
