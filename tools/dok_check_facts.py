#!/usr/bin/env python3
"""Mechanical check of Dokumentasi facts files: keys present, D7 held, every yes has file:line evidence, score = formula.
Usage (from ROOT): python3 -I tools/dok_check_facts.py <folder>...   Prints one line per folder."""
import json, re, sys

LINE = re.compile(r"[\w./-]*\.\w+:\d+|[\w./-]+\.(png|jpe?g|svg|webp|gif|pdf|ya?ml|json)\b", re.I)
NO_LINE_NEEDED = {"D1", "D2", "D3", "D4", "D5", "D6", "D9"}  # absence items: evidence is what was read, no line to cite
for folder in sys.argv[1:]:
    try:
        f = json.load(open(f"reports/dok/facts/{folder}.json", encoding="utf-8"))
    except Exception as e:
        print(f"{folder}: FACTS MISSING/INVALID ({e.__class__.__name__})"); continue
    mc, pc = f.get("mistakes_checked", {}), f.get("practices_checked", {})
    probs = []
    if sorted(mc) != sorted(f"D{i}" for i in range(1, 12)): probs.append("D-keys")
    if sorted(pc) != sorted(f"Q{i}" for i in range(1, 8)): probs.append("Q-keys")
    if mc.get("D7", {}).get("result") != "HELD": probs.append("D7-not-HELD")
    if pc.get("Q5", {}).get("result") != "DROPPED": probs.append("Q5-not-DROPPED")
    for k, v in {**mc, **pc}.items():
        if v.get("result") == "yes" and k not in NO_LINE_NEEDED and not LINE.search(v.get("evidence", "")):
            probs.append(f"{k}:no-file-evidence")
        if v.get("result") not in ("yes", "no", "N/A", "UNVERIFIABLE", "HELD", "DROPPED"): probs.append(f"{k}:bad-result")
    M = [k for k, v in mc.items() if v.get("result") == "yes" and k != "D7"]
    P = [k for k, v in pc.items() if v.get("result") == "yes"]
    score = max(1, min(10, 5 + min(len(P), 5) - len(M)))
    print(f"{folder}: score={score} M={','.join(sorted(M, key=lambda x:int(x[1:])))} P={','.join(sorted(P))} {'OK' if not probs else 'PROBLEMS ' + ' '.join(probs)}")
