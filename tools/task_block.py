#!/usr/bin/env python3
"""Print the per-team task block for subagents. Usage (from ROOT): python3 -I tools/task_block.py <row>..."""
import csv, sys
rows = {r['row']: r for r in csv.DictReader(open('tools/teams_27plus.csv', encoding='utf-8'))}
for n in sys.argv[1:]:
    r = rows[n]; fs = r['folders'].split(';')
    print(f"""Read and follow exactly: /home/toni/Documents/source/PNS/lomba_magma_api_hack/tools/agent_prompt.md

TEAM: {r['team']}
FOLDER: {fs[0]}
FOLDERS: {r['folders']}
SCAN_DIRS: {r['scan_dirs']}   (under source_code/)
ROW_ORIGINAL: {r['row']}
LIVE_ROW: {r['live_row']}
APP_URL: {r['app_url'] or '(empty cell)'}
SOURCE_URL: {r['source_url']}
Pinned tool output: reports/tool_output/<each folder>/.
-----""")
