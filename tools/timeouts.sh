#!/usr/bin/env bash
# HINT ONLY (I12): lists outbound HTTP call sites and timeout settings in non-test own code. Read each call before deciding.
# Usage: bash tools/timeouts.sh <dir>...
EXC=(--exclude-dir=node_modules --exclude-dir=vendor --exclude-dir=.git --exclude-dir=dist --exclude-dir=build --exclude-dir=.next --exclude-dir=.dart_tool --exclude-dir=target --exclude-dir=tests --exclude-dir=test --exclude-dir=__tests__ --exclude-dir=.venv)
INC=(--include='*.js' --include='*.ts' --include='*.tsx' --include='*.jsx' --include='*.mjs' --include='*.py' --include='*.php' --include='*.dart' --include='*.kt' --include='*.java' --include='*.go' --include='*.rs' --include='*.html' --include='*.vue')
for d in "$@"; do
  echo "== $d : call sites"
  grep -rnE "${EXC[@]}" "${INC[@]}" -e '\bfetch\(' -e 'axios(\.[a-z]+)?\(' -e 'requests\.(get|post|put|delete)\(' -e 'httpx\.' -e 'Http::' -e 'Guzzle|new Client\(' -e 'http\.(get|post)\(' -e 'dio\.(get|post)' -e 'OkHttpClient|Retrofit' -e 'http\.NewRequest|http\.Get\(' -e 'reqwest::' "$d" 2>/dev/null | grep -v -E '\.test\.|_test\.|\.spec\.|\.min\.js' | cut -c1-200 | head -60
  echo "== $d : timeout settings"
  grep -rnE "${EXC[@]}" "${INC[@]}" -i -e 'timeout' -e 'AbortSignal' -e 'AbortController' "$d" 2>/dev/null | grep -v -E '\.test\.|_test\.|\.spec\.|\.min\.js' | cut -c1-200 | head -40
done
