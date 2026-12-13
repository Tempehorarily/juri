"""Merge reports/i12/<folder>.json (strict I12 ruling of 14 Dec 2026) into
reports/facts/<folder>.json and update reports/scores.csv for that row.
Run from ROOT: python3 -I tools/apply_i12.py <folder>...
Prints one line per team: old score -> new score."""
import csv, json, sys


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
    new = json.load(open(f"reports/i12/{folder}.json", encoding="utf-8"))
    if new.get("result") not in ("yes", "no"):
        sys.exit(f"{folder}: bad result {new.get('result')!r}")
    old_s, _, _ = score(f)
    old = f["mistakes_checked"].get("I12", {})
    f["mistakes_checked"]["I12"] = {
        "result": new["result"], "evidence": new["evidence"],
        "i12_ruling_2026_12_14": f"strict I12 re-audit; old={old.get('result')}; {new.get('reason_if_changed', '')}".strip()}
    new_s, m, p = score(f)
    json.dump(f, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    r = by_folder[folder]
    r[4], r[5], r[6] = str(new_s), ",".join(m), ",".join(p)
    if new["result"] != old.get("result"):
        with open(f"reports/{folder}.md", "a", encoding="utf-8") as fh:
            fh.write(f"\n\n## I12 strict re-audit (14 Dec 2026)\nI12 changed {old.get('result')} -> {new['result']}: {new['evidence']}\n**Nilai Implementasi: {old_s} -> {new_s}.**\n")
    print(f"{folder}: {old_s} -> {new_s}  I12 {old.get('result')}->{new['result']}")

with open("reports/scores.csv", "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(hdr)
    w.writerows(body)
