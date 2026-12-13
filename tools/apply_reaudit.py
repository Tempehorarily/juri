"""Merge reports/reaudit/<folder>.json (I1, I13, P1, P2, P4 under the final rules) into
reports/facts/<folder>.json and update reports/scores.csv for that row.
Run from ROOT: python3 -I tools/apply_reaudit.py <folder>...
Prints one line per team: old score -> new score and the items that changed."""
import csv, json, sys

ITEMS = {"I1": "mistakes_checked", "I13": "mistakes_checked",
         "P1": "practices_checked", "P2": "practices_checked", "P4": "practices_checked"}


def score(f):
    m = [k for k, v in f["mistakes_checked"].items() if v.get("result") == "yes"]
    p = [k for k, v in f["practices_checked"].items() if v.get("result") == "yes"]
    order = lambda k: int(k[1:])
    m.sort(key=order); p.sort(key=order)
    return max(1, min(10, 5 + min(len(p), 5) - len(m))), m, p


rows = list(csv.reader(open("reports/scores.csv", encoding="utf-8")))
hdr, body = rows[0], rows[1:]
by_folder = {r[3].split(";")[0]: r for r in body}

for folder in sys.argv[1:]:
    fp = f"reports/facts/{folder}.json"
    f = json.load(open(fp, encoding="utf-8"))
    ra = json.load(open(f"reports/reaudit/{folder}.json", encoding="utf-8"))
    old_s, _, _ = score(f)
    changed = []
    for k, sec in ITEMS.items():
        new = ra[k]
        old = f[sec][k]
        if new["result"] != old.get("result"):
            changed.append(f"{k}:{old.get('result')}->{new['result']}")
        f[sec][k] = {"result": new["result"], "evidence": new["evidence"],
                     "reaudit_2026_12_14": f"final rules; old={old.get('result')}; {new.get('reason_if_changed','')}".strip()}
    f["deploy_part"] = ra.get("deploy_part", "")
    new_s, m, p = score(f)
    json.dump(f, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    r = by_folder[folder]
    r[4], r[5], r[6] = str(new_s), ",".join(m), ",".join(p)
    print(f"{folder}: {old_s} -> {new_s}  {' '.join(changed) or 'no change'}")

w = csv.writer(open("reports/scores.csv", "w", encoding="utf-8", newline=""), lineterminator="\n")
w.writerow(hdr)
for r in sorted(body, key=lambda r: int(r[0])):
    w.writerow(r)
