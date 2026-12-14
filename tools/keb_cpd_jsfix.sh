#!/usr/bin/env bash
# NOT PART OF THE OFFICIAL MEASURE: do not run unless Toni rules R15(b) (reports/keb/rulings_pending_2026-12-14.md). Results were reverted on 14 Dec 2026.
# Usage: tools/keb_cpd_jsfix.sh <slug>   (run inside: nix-shell -p pmd; after tools/keb_cpd.sh)
# CPD's ecmascript lexer skips some JS files (template literals, some non-ASCII). When it skipped any file,
# re-run the SAME JS file set through the typescript lexer (TS is a superset of JS) via .ts/.tsx-named symlinks,
# and keep the TS result only if it skips fewer files. Same rule for every team. The original ecmascript
# output is kept as ecmascript_orig.*; symlinks live in <out>/jsmirror/ and map 1:1 to the original paths.
set -u
slug=$1
root=$(cd "$(dirname "$0")/.." && pwd)
out=${CPD_OUT:-$root/reports/keb/cpd}/$slug
min=${CPD_MIN_TOKENS:-100}
[ -s "$out/ecmascript.err" ] && grep -q 'Skipping file' "$out/ecmascript.err" || { echo "nofix $slug"; exit 0; }
m="$out/jsmirror"; rm -rf "$m"; mkdir -p "$m"; : >"$out/ecmascript_ts.files"
i=0; while read -r f; do i=$((i+1)); case "$f" in *.jsx) ext=tsx;; *) ext=ts;; esac
  l="$m/$i.$(basename "$f").$ext"; ln -s "$f" "$l"; echo "$l" >>"$out/ecmascript_ts.files"; done <"$out/ecmascript.files"
pmd cpd --language typescript --encoding UTF-8 --minimum-tokens "$min" --format xml --no-fail-on-violation --no-fail-on-error \
  --file-list "$out/ecmascript_ts.files" --report-file "$out/ecmascript_ts.xml" 2>"$out/ecmascript_ts.err" >/dev/null
a=$(grep -c 'Skipping file' "$out/ecmascript.err"); b=$(grep -c 'Skipping file' "$out/ecmascript_ts.err")
if [ "$b" -lt "$a" ]; then
  for x in files xml err; do mv "$out/ecmascript.$x" "$out/ecmascript_orig.$x"; mv "$out/ecmascript_ts.$x" "$out/ecmascript.$x"; done
  echo "fixed $slug skipped $a -> $b"
else rm -f "$out"/ecmascript_ts.*; rm -rf "$m"; echo "kept $slug skipped $a (ts $b)"; fi
