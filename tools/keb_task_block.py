#!/usr/bin/env python3
"""Print the per-team Keberlanjutan task block for subagents. Usage (from ROOT): python3 -I tools/keb_task_block.py <row>..."""
import csv, sys
rows = {r['row']: r for r in csv.DictReader(open('tools/keb_teams.csv', encoding='utf-8'))}
for n in sys.argv[1:]:
    r = rows[n]; fs = r['folders'].split(';')
    print(f"""Read and follow exactly: /home/toni/Documents/source/PNS/lomba_magma_api_hack/tools/keb_agent_prompt.md

TEAM: {r['team']}
FOLDER: {fs[0]}
FOLDERS: {r['folders']}
SCAN_DIRS: {r['scan_dirs']}   (under source_code/)
ROW_ORIGINAL: {r['row']}
LIVE_ROW: {r['live_row']}
SOURCE_URL: {r['source_url']}
-----""")
