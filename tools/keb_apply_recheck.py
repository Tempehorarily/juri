#!/usr/bin/env python3
"""Merge reports/keb/recheck/<folder>.json (S1,S3,S4,K1,K3,K5 under Toni's rulings of 14 Dec 2026) into
reports/keb/facts/<folder>.json. K5: proprietary[].counted is set from recheck 'proprietary_counted'
(matched by family name, case-insensitive substring either way); if K5 is no/N/A every counted flag is cleared.
Usage (from ROOT): python3 -I tools/keb_apply_recheck.py <folder>...   (archive first: reports/keb/archive/pre_rulings_2026-12-14/)"""
import json, sys

ITEMS = {"S1": "practices_checked", "S3": "practices_checked", "S4": "practices_checked",
         "K1": "mistakes_checked", "K3": "mistakes_checked", "K5": "mistakes_checked"}


def match(a, b):
    a, b = a.lower(), b.lower()
    return a in b or b in a or a.split()[0] == b.split()[0]


for folder in sys.argv[1:]:
    rp = f"reports/keb/recheck/{folder}.json"; fp = f"reports/keb/facts/{folder}.json"
    try:
        r = json.load(open(rp, encoding="utf-8"))
    except Exception as e:
        print(f"{folder}: RECHECK MISSING/INVALID ({e.__class__.__name__})"); continue
    f = json.load(open(fp, encoding="utf-8"))
    changed = []
    for k, sect in ITEMS.items():
        new = r["items"].get(k)
        if not new: print(f"{folder}: recheck lacks {k}"); continue
        old = f[sect][k].get("result")
        if new["result"] != old: changed.append(f"{k}:{old}>{new['result']}")
        f[sect][k] = {"result": new["result"], "evidence": "Recheck 14 Dec 2026 (Toni rulings): " + new.get("evidence", "")}
    pc = [x for x in r.get("proprietary_counted", []) if x]
    k5 = f["mistakes_checked"]["K5"]["result"]
    for p in f.get("proprietary", []):
        p["counted"] = bool(k5 == "yes" and any(match(p.get("family", ""), c) for c in pc))
    if k5 == "yes" and not any(p.get("counted") for p in f.get("proprietary", [])):
        for c in pc:
            f.setdefault("proprietary", []).append({"family": c, "counted": True, "used_at": "see recheck", "required": True})
        if "PROPRIETARY" not in " ".join(f.get("flags", [])): f.setdefault("flags", []).append("PROPRIETARY")
    f.setdefault("notes", []).append(f"Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed {', '.join(changed) or 'none'}. "
                                     + " | ".join(r.get("notes", []))[:600])
    json.dump(f, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{folder}: changed {', '.join(changed) or 'none'}")
