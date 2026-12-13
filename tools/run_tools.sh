#!/usr/bin/env bash
# Usage: tools/run_tools.sh <repo_dir> <slug>   (run inside: nix-shell -p gitleaks semgrep scc osv-scanner)
# Static analysis only. Same command and flags for every team. Never runs the submitted code.
set -u
repo=$1; slug=$2
root=$(cd "$(dirname "$0")/.." && pwd)
out=$root/reports/tool_output/$slug; mkdir -p "$out"
EXC="node_modules,vendor,.git,dist,build,.next,.dart_tool,Pods,.gradle,target"
timeout 300 gitleaks dir "$repo" --max-target-megabytes 2 --redact --no-banner --report-format json --report-path "$out/gitleaks.json" >/dev/null 2>"$out/gitleaks.err"
scc --format json --exclude-dir "$EXC" "$repo" >"$out/scc.json" 2>/dev/null
cfg=(); for l in javascript typescript python java kotlin go php; do cfg+=(--config "$root/tools/semgrep-rules/$l"); done
timeout 420 semgrep scan --metrics off --disable-version-check --quiet --json --severity ERROR "${cfg[@]}" \
  --exclude node_modules --exclude vendor --exclude dist --exclude build --exclude .next --exclude '*.min.js' --exclude '*.lock' \
  -o "$out/semgrep.json" "$repo" 2>"$out/semgrep.err"
timeout 300 osv-scanner scan source -r --offline-vulnerabilities --download-offline-databases --format json "$repo" >"$out/osv.json" 2>"$out/osv.err"
echo "done $slug"
