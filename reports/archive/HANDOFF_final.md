# HANDOFF: read this first in a new session

Project: scoring MAGMA API Hackathon 2026 repositories as **Juri Kode** (juror: Toni). Aspect: **Implementasi**. Last updated 14 Dec 2026, after the smoke test and calibration round.

## Read in this order
1. `AGENTS.md` (draft 6): shared scoring rules (limits, inputs, process, output).
2. `aspects/implementasi.md` (draft 2): **Toni's aspect**. Score formula, the 20 mistakes (I1-I20), the 7 practices (P1-P7), the definition of real tests, stack equivalents.
3. `aspects/checks.md`: shared regulation checks.
4. `agent.md`: folder layout, row numbering, open source items.
5. `reports/smoke_test_2026-12-14.md`: everything found in the smoke test and calibration.
`aspects/api.md`, `keberlanjutan.md`, `dokumentasi.md` are drafts for the other jurors (Gentur). Do not score them.

## Decisions (do not re-ask)
- Each Juri Kode scores **one aspect for all teams**. Toni = Implementasi. Jurors score independently, no averaging.
- Scores are whole numbers 0-10. 0 only for a blank source URL, or a URL still unreachable after one retry. Weights and the combined score across aspects come later.
- **Implementasi formula: `Score = 5 + min(P, 5) - M`, limited to 1..10.** M = mistakes (1 point each, all equal, each counted once). P = maturity practices with a **read `file:line`**.
- Mistakes that overlap another aspect are deducted in both. Within this aspect one root cause counts once.
- I8 counts **transitive** runtime vulnerabilities (not dev-only files or tooling scripts). I16 = a logic file over 800 lines **and** at least 25% of the team's own code in that language. P5 uses the real-test definition (5+ cases, calling own code, 10+ assertions, not template tests).
- Refinements from calibration: I17 does not count demo videos, documentation PDFs, or data the app reads (built APKs and zips duplicating the source do count). I18 ignores default listening host/port and overridable values. I20 counts only scripts, Docker `CMD`, and documented run commands.
- Latest commit as pulled. **Static review only**: never run, build, or install submitted code. Static analysis tools are allowed (via `nix-shell`), pinned, same command for every team.
- Output is **local only** (`reports/`). Never write to the online Google Sheet or any online document. Never copy demo logins (sheet columns G, H) anywhere.
- Order: first in, first out (sheet order). Calibration round (rows 2-6) is done.
- Row 55 (team Semar Muda, `github.com/williamu04/siagalawu`) is a **blank record**: repo was 404. Leave score blank and list as `PENDING-SOURCE`. Re-check once before the final pass. If still unreachable, give 0. If it works, fetch it into `source_code/55_williamu04__siagalawu` and score it.
- Proprietary-service policy and the combined score/weights come later (record `PROPRIETARY` only).
- UNLISTED decisions (Toni, 14 Dec): panicking shortcuts (Rust `unwrap()`/`expect()`, Kotlin `!!`, Dart `!`) stay `UNLISTED`, no point. AI-tool folders (`.claude/`, `.cursor/`, `.aider*`) are not I17 junk, stay `UNLISTED`. Docs claiming a clean dependency scan while osv finds issues: no extra point (I8 covers it), note in report only.
- Rulings after the rows 7-11 re-run (Toni, 14 Dec): I16 counts scc **code** lines; I18 only environment-specific values (own backend URL, MAGMA base, per-deployment hosts, local paths), not fixed public endpoints (OSM tiles, Overpass, BNPB GIS, attribution links); I20 also counts an own module imported by an entry point but missing from the source; I1 also counts a real password/login hard-coded in client code; P4 accepts deliberate console logging when a real central error handler exists. All in `aspects/implementasi.md` and `tools/agent_prompt.md`.
- A message "check 21 again" followed by "ignore check 21 again" was sent during the session: nothing to do for row 21.

## State
- All submissions are in `source_code/` (about 4 GB, 112 folders). Only original row 55 has no source. Zips are **not extracted** yet: rows 25, 32, 33, 41, 42, 44, 53, 65, 86, 93, 96, 99, 109 (row 8 is already extracted under `8_drive/Tim-Let Lumpoe/`). Extract each into a fresh empty directory when its turn comes. Rows 5 and 25 were private/404 earlier; retry once.
- **Scored with line-by-line evidence (calibration, rows 2-6):** 3, 8, 4, 9, 10. Facts in `reports/facts/<folder>.json`, reports in `reports/<folder>.md`.
- `reports/scores.csv` has rows 2-11. `reports/tool_output/` has raw gitleaks/semgrep/scc/osv output for rows 2-11 (regenerable).

## Progress (14 Dec, session 2)
- Earlier scores for rows 2-11 are kept in `reports/archive/` (moved out of this file so per-team subagents cannot anchor on them).
- Not yet re-checked under the widened I1/I20 rules: rows 2-6 and 8-11.
- Tool output for rows 12-22 is ready in `reports/tool_output/` (log `reports/batch_12_22.log`). Next batch: rows 12-22 (10 folders; original 16 does not exist).
- Per-team subagent: general-purpose, background, prompt = "Read and follow exactly: ROOT/tools/agent_prompt.md" + TEAM, FOLDER, ROW_ORIGINAL, LIVE_ROW, APP_URL, SOURCE_URL. Team list (no logins) in the session scratchpad `teams.csv`; regenerate from the CSV export if lost.

## Tools (static analysis)
- `tools/run_tools.sh <repo_dir> <slug>`: gitleaks (`--max-target-megabytes 2`, 300 s timeout), scc, semgrep (ERROR only, rules from `tools/semgrep-rules`), osv-scanner offline. Run inside `nix-shell -p gitleaks semgrep scc osv-scanner`. `tools/run_batch.sh <folder>...` runs several, about 1 minute per team. **Run batches with `run_in_background` and no extra `nohup`/`&`** (a duplicate background copy collided earlier).
- `tools/survey.sh <repo_dir>`: quick structure survey (manifests, lockfiles, env templates, tests, CI, largest files, MAGMA refs). `tools/summarize.py <slug>` summarises the tool output (run with `python3 -I`). `tools/practices.sh`: noisy grep hints for P1-P7. **Do not trust it as evidence**: it gave 3 wrong claims out of 6 on top teams.
- `tools/semgrep-rules` is a shallow clone of `https://github.com/semgrep/semgrep-rules` at commit `42b26ef1bb1f6335270e25cc27133deb16edd416`. If it is missing on the new PC, clone it and check out that commit. The osv offline database was downloaded on first run (location is the osv-scanner cache). Record tool versions in `reports/tools.json` (not written yet): gitleaks 8.30.1, semgrep 1.180.0, scc 4.1.0, osv-scanner 2.7.0.

## Lessons from the smoke test
1. **Grep is a hint, not evidence.** "Rate limit" names are reused for outbound limits (row 5), and a config setting may never be used (row 7). Read the line and put it in the facts file.
2. The original design (`10 - mistakes + bonus`) gave 7 of 10 teams a 10. Adding practices and a base of 5 spread scores 3-10.
3. The file-size rule must be relative, or it only flags big projects.
4. Real cost is reading. For 101 more teams, use **one subagent per team with the same instructions** (agreed in `AGENTS.md`), two passes (facts, then score), a fresh context each time. Ask Toni to confirm before spawning agents.
5. `UNLISTED` items to decide: Rust `unwrap()` sites (row 5: 128 in non-test code), a committed `.claude/` folder (row 4), row 3 docs claim a clean `pip-audit` while osv finds critical transitive packages.

## Next steps
1. Done: `UNLISTED` items decided (see Decisions). Toni approved subagents: rows 7-11 first as a small batch, Toni checks, then continue in batches.
2. Get the team list in sheet order. The CSV export works without login: `https://docs.google.com/spreadsheets/d/1ZrDuy4i0sft2Rsd3Iu1uvX2MEOUkEFXFqhRvd4adHcw/export?format=csv`. Download it into a scratch folder (not the project) and keep only team name, source URL, and timestamp. It contains demo logins: do not copy or store those. Live sheet row = original row for rows up to 15; original minus 1 after that (junk row 16 was deleted).
3. Run rows 7-11 again with the full 20-item check, then rows 12 onward. Per team: `tools/run_tools.sh`, read the fixed reading set (see `aspects/implementasi.md` section 3), write `reports/facts/<folder>.json` and `reports/<folder>.md`, append to `reports/scores.csv`.
4. Outlier review after all teams. If the checklist changes, re-score every team from the saved facts.
5. Toni pastes the `Nilai Implementasi` column into the sheet by hand.

## Environment notes
- Drive downloads were made with `gdown` in a python venv (not copied): `python3 -m venv v && v/bin/pip install gdown`. The system `zstd` was broken; use `gzip` for archives.
- The USB drive `/run/media/toni/BAROKAH/` is exFAT. A partial copy of the docs and a broken 4 KB `lomba_magma_api_hack.tar.zst` may be there: delete the broken file. Use a `tar -czf` archive to copy the project (exFAT has no symlinks).
- If something here conflicts with Toni's newest instruction, follow Toni and update this file.

## Smoke test v3 (rows 2-26, latest rules) — DONE 14 Dec
- 24 teams (folders 2-26, no 16) scored fresh; results in `reports/scores.csv`, summary and open rulings in `reports/smoke_test_v3_2026-12-14.md`. Old results in `reports/archive/`.
- Rulings applied (I7 WMS, I13 strict, P1 general API, P2 live config, I18 allowlist, I19 per part, row 25 zip). Final v3 scores in `reports/scores.csv`. Rules are in `aspects/implementasi.md` section 10 and `tools/agent_prompt.md`.
- Next: continue with row 27+ (run tools first, then one subagent per team).
