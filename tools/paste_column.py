#!/usr/bin/env python3
"""Build the paste-ready score column for the live sheet.

Run from the project root:  python3 -I tools/paste_column.py

Writes:
  reports/paste_column.txt   one score per line, live rows 2..N in order (paste into the score column starting at sheet row 2)
  reports/paste_check.tsv    live_row, original row, team, score: compare the team names with the sheet before pasting
Fails loudly if a live row is missing or duplicated.
"""
import csv
import sys

rows = list(csv.DictReader(open("reports/scores.csv", encoding="utf-8")))
by_live = {}
for r in rows:
    live = int(r["live_row"])
    expect = int(r["row"]) if int(r["row"]) <= 15 else int(r["row"]) - 1
    if live != expect:
        sys.exit(f"row {r['row']}: live_row {live} != expected {expect}")
    if live in by_live:
        sys.exit(f"duplicate live_row {live}")
    by_live[live] = r

lo, hi = min(by_live), max(by_live)
missing = [x for x in range(lo, hi + 1) if x not in by_live]
if lo != 2 or missing:
    sys.exit(f"live rows must run 2..{hi} without gaps; start={lo} missing={missing}")

with open("reports/paste_column.txt", "w", encoding="utf-8") as f:
    for live in range(lo, hi + 1):
        f.write(by_live[live]["Nilai Implementasi"] + "\n")
with open("reports/paste_check.tsv", "w", encoding="utf-8") as f:
    f.write("live_row\trow\tteam\tNilai Implementasi\n")
    for live in range(lo, hi + 1):
        r = by_live[live]
        f.write(f"{live}\t{r['row']}\t{r['team']}\t{r['Nilai Implementasi']}\n")
print(f"ok: {len(by_live)} teams, sheet rows {lo}..{hi}")
