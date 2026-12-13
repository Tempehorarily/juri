#!/usr/bin/env python3
"""Mechanical check of facts files: keys present, every yes has file:line evidence, score = formula.
Usage (from ROOT): python3 -I tools/check_facts.py <folder>...   Prints one line per folder."""
import json, re, sys

LINE = re.compile(r"[\w./-]*\.\w+:\d+|[\w./-]+\.\w+\b")  # file:line (dotfiles like .env:4 included), or a file name (for I17 paths)
for folder in sys.argv[1:]:
    try:
        f = json.load(open(f"reports/facts/{folder}.json", encoding="utf-8"))
    except Exception as e:
        print(f"{folder}: FACTS MISSING/INVALID ({e.__class__.__name__})"); continue
    mc, pc = f.get("mistakes_checked", {}), f.get("practices_checked", {})
    probs = []
    if sorted(mc) != sorted(f"I{i}" for i in range(1, 21)): probs.append("I-keys")
    if sorted(pc) != sorted(f"P{i}" for i in range(1, 8)): probs.append("P-keys")
    for k, v in {**mc, **pc}.items():
        if v.get("result") == "yes" and k not in ("I2", "I9", "I19") and not LINE.search(v.get("evidence", "")): probs.append(f"{k}:no-file-evidence")
    M = [k for k, v in mc.items() if v.get("result") == "yes"]
    P = [k for k, v in pc.items() if v.get("result") == "yes"]
    score = max(1, min(10, 5 + min(len(P), 5) - len(M)))
    print(f"{folder}: score={score} M={','.join(sorted(M, key=lambda x:int(x[1:])))} P={','.join(sorted(P))} {'OK' if not probs else 'PROBLEMS ' + ' '.join(probs)}")
