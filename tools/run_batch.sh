#!/usr/bin/env bash
cd "$(dirname "$0")/.."
for d in "$@"; do tools/run_tools.sh "source_code/$d" "$d"; done
