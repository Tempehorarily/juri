#!/usr/bin/env python3
"""Build the paste-ready "Nila Keberlanjutan" column for the live sheet.

Run from the project root:  python3 -I tools/dok_paste_column.py

Writes:
  reports/keb/paste_column.txt   one score per line, live rows 2..N in order (paste into "Nila Keberlanjutan" starting at sheet row 2)
  reports/keb/paste_check.tsv    live_row, original row, team, score: compare the team names with the sheet before pasting
Fails loudly if a live row is missing or duplicated, or if the team list differs from the Implementasi one.
"""
import csv
import sys

COL = "Nila Keberlanjutan"
rows = list(csv.DictReader(open("reports/keb/scores.csv", encoding="utf-8")))
impl = {r["row"]: r for r in csv.DictReader(open("reports/scores.csv", encoding="utf-8"))}
if set(impl) != {r["row"] for r in rows}:
    sys.exit("row set differs from reports/scores.csv")
by_live = {}
for r in rows:
    live = int(r["live_row"])
    expect = int(r["row"]) if int(r["row"]) <= 15 else int(r["row"]) - 1
    if live != expect:
        sys.exit(f"row {r['row']}: live_row {live} != expected {expect}")
    if live in by_live:
        sys.exit(f"duplicate live_row {live}")
    if impl[r["row"]]["live_row"] != r["live_row"]:
        sys.exit(f"row {r['row']}: live_row differs from reports/scores.csv")
    s = int(r[COL])
    if not (0 <= s <= 10) or (s == 0 and "SOURCE-UNREACHABLE" not in r["flags"]):
        sys.exit(f"row {r['row']}: bad score {s}")
    by_live[live] = r

lo, hi = min(by_live), max(by_live)
missing = [x for x in range(lo, hi + 1) if x not in by_live]
if lo != 2 or missing:
    sys.exit(f"live rows must run 2..{hi} without gaps; start={lo} missing={missing}")

with open("reports/keb/paste_column.txt", "w", encoding="utf-8") as f:
    for live in range(lo, hi + 1):
        f.write(by_live[live][COL] + "\n")
with open("reports/keb/paste_check.tsv", "w", encoding="utf-8") as f:
    f.write(f"live_row\trow\tteam\t{COL}\n")
    for live in range(lo, hi + 1):
        r = by_live[live]
        f.write(f"{live}\t{r['row']}\t{r['team']}\t{r[COL]}\n")
print(f"ok: {len(by_live)} teams, sheet rows {lo}..{hi}")
