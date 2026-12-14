#!/usr/bin/env python3
"""Mechanical check of Keberlanjutan facts files: keys present, every yes has file:line evidence,
K4 agrees with the CPD measure, K5 agrees with the proprietary list, score = formula.
Usage (from ROOT): python3 -I tools/keb_check_facts.py <folder>...   Prints one line per folder."""
import json, re, subprocess, sys

LINE = re.compile(r"[\w./-]*\.\w+:\d+", re.I)
K4_THRESHOLD = 2.0
NO_LINE_NEEDED = {"K4"}  # K4 evidence is the CPD summary line
for folder in sys.argv[1:]:
    try:
        f = json.load(open(f"reports/keb/facts/{folder}.json", encoding="utf-8"))
    except Exception as e:
        print(f"{folder}: FACTS MISSING/INVALID ({e.__class__.__name__})"); continue
    mc, pc = f.get("mistakes_checked", {}), f.get("practices_checked", {})
    probs = []
    if sorted(mc) != sorted(f"K{i}" for i in range(1, 6)): probs.append("K-keys")
    if sorted(pc) != sorted(f"S{i}" for i in range(1, 8)): probs.append("S-keys")
    for k, v in {**mc, **pc}.items():
        r = v.get("result")
        if r not in ("yes", "no", "N/A", "UNVERIFIABLE"): probs.append(f"{k}:bad-result")
        if r == "yes" and k not in NO_LINE_NEEDED and not LINE.search(v.get("evidence", "")):
            probs.append(f"{k}:no-file-evidence")
    # K4 vs CPD
    out = subprocess.run([sys.executable, "-I", "tools/keb_cpd_summary.py", folder], capture_output=True, text=True).stdout
    m = re.search(r"dup_pct=([\d.]+)", out)
    if m:
        want = "yes" if float(m.group(1)) >= K4_THRESHOLD else "no"
        if mc.get("K4", {}).get("result") not in (want, "UNVERIFIABLE"): probs.append(f"K4!=cpd({m.group(1)}%)")
    else:
        probs.append("no-cpd")
    # K5 vs proprietary list
    prop = f.get("proprietary", [])
    counted = [p.get("family") for p in prop if p.get("counted")]
    k5 = mc.get("K5", {}).get("result")
    if counted and k5 != "yes": probs.append("K5-should-be-yes")
    if not counted and k5 == "yes": probs.append("K5-yes-but-none-counted")
    if prop and "PROPRIETARY" not in " ".join(f.get("flags", [])): probs.append("PROPRIETARY-flag-missing")
    M = [k for k, v in mc.items() if v.get("result") == "yes"]
    P = [k for k, v in pc.items() if v.get("result") == "yes"]
    score = max(1, min(10, 5 + min(len(P), 5) - len(M)))
    print(f"{folder}: score={score} M={','.join(sorted(M))} P={','.join(sorted(P))} prop={len(prop)}/{len(counted)}counted "
          f"{'OK' if not probs else 'PROBLEMS ' + ' '.join(probs)}")
