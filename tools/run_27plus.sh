#!/usr/bin/env bash
# Runs the pinned static tools for every scan dir in tools/teams_27plus.csv (slug = folder name).
# Usage: nix-shell -p gitleaks semgrep scc osv-scanner --run tools/run_27plus.sh
cd "$(dirname "$0")/.."
python3 -I -c "
import csv
for r in csv.DictReader(open('tools/teams_27plus.csv',encoding='utf-8')):
    fs=r['folders'].split(';'); ds=r['scan_dirs'].split(';')
    for f in fs:
        d=[x for x in ds if x.split('/')[0]==f]
        print(f, d[0] if len(d)==1 else f)
" | while read -r slug dir; do
  [ -s "reports/tool_output/$slug/scc.json" ] && { echo "skip $slug"; continue; }
  tools/run_tools.sh "source_code/$dir" "$slug"
done
