# Smoke test v3: Implementasi, first 24 teams (original rows 2-26, live rows 2-25)

All 24 teams scored fresh under the latest rules (aspects/implementasi.md incl. 14 Dec rulings), one subagent per team with `tools/agent_prompt.md`. Every facts file passes `tools/check_facts.py` (all I1-I20/P1-P7 keys, file evidence for each yes, score = formula). Previous results: `reports/archive/smoke_v2_2026-12-14/`.

Distribution: 1x1, 2x2, 1x3, 1x4, 3x5, 2x6, 6x7, 1x8, 3x9, 4x10.
Most common mistakes: I13 (9), I16 (7), I12/I17/I18 (6 each), I7/I8/I9 (5). Practices: P3 22, P7 19, P4 17, P5 16, P1 15, P2 11, P6 6.

## Changes vs v2 (rows 2-11)
2: 3->2 (new I1 hard-coded super-admin login, I13). 3: 8->9 (P1 found: main.py:67-79 inbound per-IP limiter, verified). 5: 9->8 (I13 IndexedDB empty catches). 6: 10->9 (I7 public WMS). 8: 3->6 (run-to-run disagreement on I5, I13, P3). 9: 9->10 (I13 judged not met this run).

## Run-to-run consistency problems (need a ruling, not a re-roll)
- I13 on intentional skip/fallback catches: row 9 (routes-analysis.js:181 `catch { /* lewati */ }`) and row 8 (notifications.js:83-87 drops non-404/410 web-push errors, verified by hand) flipped between runs.
- I5/P3 on hand-written bounds checks: row 8.

## Borderline calls for the juror
- I7 for browser/mobile loading public MAGMA WMS tiles (no credentials): rows 6, 14, 19, 22, 26. Agents also raised CRITICAL-SECURITY for this; no secret is exposed.
- P1 from a login-only limiter (row 15, rate_limiter.py wired to auth.py:206-217).
- P2 only from a Caddy deploy template marked untested (row 21).
- I18 for a deliberate MAGMA host allowlist constant (row 15, magma_transport.py:19).
- I19 when only one part (Python backend) lacks a lockfile: rows 15, 19.
- Row 25: the local copy was partial; the subagent downloaded `SRAWUNG_CODE-main (1).zip` from the team's own Drive folder and scored that. Tool output regenerated on `_extracted/` (old output in reports/archive/tool_output_25_drive_partial).

## Flags for the committee (not scored)
- DISQUALIFY-REVIEW row 14: browser UA spoofing + WAF cookie warm-up on MAGMA host (magma_client.py:403-426).
- DISQUALIFY-REVIEW row 24: tries three guessed MAGMA endpoint paths (MagmaService.php:146-151).
- MOCK-DATA rows 2, 8, 24.

## Process issues
- CLAUDE.md tells every session (incl. subagents) to read HANDOFF.md; a subagent did so. Earlier scores were moved out of HANDOFF.md to reports/archive/handoff_scores_moved.md mid-run. Rows 2-11 subagents may have seen them before that.
- The I1/I20 widening is now covered for all 24 teams (fresh run).

## Rulings applied (Toni, 14 Dec) and final v3 scores
- I7 not for public MAGMA WMS tiles (rows 6, 14, 19, 22, 26 lost I7; CRITICAL-SECURITY flag removed where it rested on I7 only).
- I13 strict: rows 8, 9 (from the run disagreement) plus 6, 15, 24, 25 (re-check by grep + reading every hit in the 13 teams that had I13 = no). Not counted: UI-only catches (audio, map camera, service-worker registration, dynamic import), Rust channel sends, JSON body parse with a null check.
- Row 25 scored from the full zip in the team's Drive folder.
- P1 needs a limit on the general API: rows 12, 14, 15, 19, 24 lost P1. P2 needs live config: row 21 lost P2. Allowlist host not I18: row 15. I19 per part: unchanged.
Final distribution (24 teams): 1x1, 1x2, 2x3, 2x4, 4x5, 1x6, 5x7, 1x8, 4x9, 3x10. I13 is now the most common mistake (13 of 24).
