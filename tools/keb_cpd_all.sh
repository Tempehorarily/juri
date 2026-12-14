#!/usr/bin/env bash
# Run keb_cpd.sh for every team in tools/keb_teams.csv (inside: nix-shell -p pmd). Usage: tools/keb_cpd_all.sh [row...]
# Per-team excludes (build/sync-script copies only) come from tools/keb_cpd_excludes.csv and are passed as CPD_EXCLUDE.
cd "$(dirname "$0")/.." || exit 1
python3 -I -c '
import csv,sys
want=set(sys.argv[1:])
ex={r["row"]:r["exclude_regex"] for r in csv.DictReader(open("tools/keb_cpd_excludes.csv",encoding="utf-8"))}
for r in csv.DictReader(open("tools/keb_teams.csv",encoding="utf-8")):
    if not want or r["row"] in want:
        print(ex.get(r["row"],"-"), r["folders"].split(";")[0], *r["scan_dirs"].split(";"), sep="\t")' "$@" |
while IFS=$'\t' read -r exclude slug dirs; do
  if [ "$exclude" = "-" ]; then tools/keb_cpd.sh "$slug" $dirs; else CPD_EXCLUDE="$exclude" tools/keb_cpd.sh "$slug" $dirs; fi
done
