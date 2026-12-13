#!/usr/bin/env bash
# HINT ONLY (I13): lists possible silent catches in non-test own code. Every hit must be read before it counts.
# Usage: bash tools/catches.sh <dir>...
EXC=(--exclude-dir=node_modules --exclude-dir=vendor --exclude-dir=.git --exclude-dir=dist --exclude-dir=build --exclude-dir=.next --exclude-dir=.dart_tool --exclude-dir=target --exclude-dir=tests --exclude-dir=test --exclude-dir=__tests__ --exclude-dir=examples --exclude-dir=.venv)
INC=(--include='*.js' --include='*.ts' --include='*.tsx' --include='*.jsx' --include='*.mjs' --include='*.py' --include='*.php' --include='*.dart' --include='*.kt' --include='*.java' --include='*.go' --include='*.rs' --include='*.html' --include='*.vue' --include='*.svelte')
for d in "$@"; do
  echo "== $d"
  grep -rnE "${EXC[@]}" "${INC[@]}" \
    -e 'catch\s*(\([^)]*\))?\s*\{\s*\}' -e '\.catch\(\s*\(\)\s*=>\s*(\{\s*\}|null|undefined)\s*\)' -e '\.catch\(\s*function\s*\(\)\s*\{\s*\}\s*\)' \
    -e 'except[^:]*:\s*(pass|\.\.\.)\s*$' -e 'catch\s*(\([^)]*\))?\s*\{\s*/[/*]' -e '^\s*_ = err' -e 'Err\(_\) => \{\}' -e 'catch \(_\) \{\s*\}' \
    "$d" 2>/dev/null | grep -v -E '\.test\.|_test\.|\.spec\.|\.min\.js' | cut -c1-220
done
