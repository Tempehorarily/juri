"""Build reports/keb/scores.csv from reports/keb/facts/*.json (score recomputed by the formula), plus row 55 = 0.
Usage (from the project root): python3 -I tools/keb_build_scores.py"""
import csv, glob, json, os
rows = []
teams = {r["row"]: r for r in csv.DictReader(open("tools/keb_teams.csv", encoding="utf-8"))}
for p in glob.glob("reports/keb/facts/*.json"):
    f = json.load(open(p, encoding="utf-8"))
    folder = os.path.basename(p)[:-5]; row = folder.split("_")[0]; t = teams[row]
    M = [k for k, v in sorted(f["mistakes_checked"].items()) if v.get("result") == "yes"]
    P = [k for k, v in sorted(f["practices_checked"].items()) if v.get("result") == "yes"]
    score = max(1, min(10, 5 + min(len(P), 5) - len(M)))
    flags = f.get("flags", [])
    unver = [k for k, v in f["mistakes_checked"].items() if v.get("result") == "UNVERIFIABLE"]
    conf = f.get("confidence", "medium")
    rows.append([int(row), t["live_row"], t["team"], t["folders"], score, ",".join(M), ",".join(P), ",".join(flags), conf])
rows.append([55, 54, "Semar Muda", "55_williamu04__siagalawu", 0, "", "", "SOURCE-UNREACHABLE", "high"])
rows.sort(key=lambda r: r[0])
with open("reports/keb/scores.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["row", "live_row", "team", "folder", "Nila Keberlanjutan", "mistakes", "practices", "flags", "confidence"])
    w.writerows(rows)
s = [r[4] for r in rows if r[0] != 55]
print(f"{len(rows)} rows; scored {len(s)}; mean {sum(s)/len(s):.2f}; range {min(s)}-{max(s)}")
print("dist", {k: s.count(k) for k in range(1, 11) if s.count(k)})
