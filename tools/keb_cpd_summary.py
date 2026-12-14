#!/usr/bin/env python3
"""Summarise PMD CPD output for Keberlanjutan K4.
Usage (from ROOT): python3 -I tools/keb_cpd_summary.py <slug>...      one line per slug
                   python3 -I tools/keb_cpd_summary.py --detail <slug> top duplications (for the facts file)
dup_lines = union of lines covered by any duplicated block, every occurrence included (SonarQube "duplicated lines density" style; overlaps counted once); measured_lines = physical lines of all analysed files (files CPD skipped for lexical errors excluded).
dup_pct = 100 * dup_lines / measured_lines."""
import glob, os, sys
import xml.etree.ElementTree as ET

def load(slug):
    d = f"{os.environ.get('CPD_OUT', 'reports/keb/cpd')}/{slug}"
    if not os.path.isdir(d):
        return None
    files, dups, errs = 0, [], []
    measured = 0
    for fl in glob.glob(f"{d}/*.files"):
        lang = os.path.basename(fl)[:-6]
        if lang.endswith("_orig"):  # pre-fallback ecmascript output kept by keb_cpd_jsfix.sh; not measured
            continue
        skipped = set()
        if os.path.exists(f"{d}/{lang}.err"):
            for ln in open(f"{d}/{lang}.err", encoding="utf-8", errors="replace"):
                if "Skipping file" in ln and "in file '" in ln:
                    skipped.add(ln.split("in file '", 1)[1].split("'", 1)[0])
        if skipped:
            errs.append(f"{lang}:skipped{len(skipped)}")
        for p in open(fl, encoding="utf-8").read().split("\n"):
            if p and p not in skipped:
                files += 1
                try:
                    with open(p, "rb") as fh:
                        measured += sum(1 for _ in fh)
                except OSError:
                    pass
        x = f"{d}/{lang}.xml"
        if not os.path.exists(x) or os.path.getsize(x) == 0:
            errs.append(f"{lang}:no-xml"); continue
        root = ET.parse(x).getroot()
        for el in root.iter():
            if el.tag.endswith("duplication"):
                locs = [(f.get("path"), int(f.get("line") or 0)) for f in el if f.tag.endswith("file")]
                dups.append((lang, int(el.get("lines") or 0), int(el.get("tokens") or 0), locs))
    covered = {}
    for _, l, _, locs in dups:
        for p, n in locs:
            covered.setdefault(p, set()).update(range(n, n + l))
    dup_lines = sum(len(v) for v in covered.values())
    return files, measured, dups, dup_lines, errs

args = sys.argv[1:]
detail = bool(args) and args[0] == "--detail"
if detail:
    args = args[1:]
for slug in args:
    r = load(slug)
    if r is None:
        print(f"{slug}: NO-CPD-OUTPUT"); continue
    files, measured, dups, dup_lines, errs = r
    pct = 100.0 * dup_lines / measured if measured else 0.0
    print(f"{slug}: files={files} measured_lines={measured} duplications={len(dups)} dup_lines={dup_lines} dup_pct={pct:.1f}"
          + (f" errors={','.join(sorted(set(errs)))}" if errs else ""))
    if detail:
        cut = len(f"{os.getcwd()}/source_code/")
        for lang, l, t, locs in sorted(dups, key=lambda d: -d[1] * len(d[3]))[:15]:
            where = "; ".join(f"{p[cut:] if p.startswith(os.getcwd()) else p}:{n}" for p, n in locs)
            print(f"  {lang} lines={l} tokens={t} x{len(locs)}: {where}")
