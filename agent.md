# Agent notes: MAGMA API Hackathon source code

## Layout
- `source_code/`: **all** submissions (the old `Tony/` folder was merged back on 14 Dec 2026). Folders are named `<row>_<owner>__<repo>` (GitHub, shallow clone) or `<row>_drive` (Google Drive download).
- `<row>` is the row number in the original "Formulir Pengumpulan (Jawaban)" sheet, before junk row 16 was deleted. Rows after 16 are now one lower in the live sheet (original 17 = current 16, and so on).

## Scoring plan
Each Juri Kode scores **one aspect for every submission** (sheet columns: Juri API, Juri Implementasi, Juri Keberlanjutan, Juri Dokumentasi). Rules for the agent are in `AGENTS.md`.

## Open items
- **Row 55** (team "Semar Muda", `github.com/williamu04/siagalawu`): kept as a **blank record** for now (Tony, 14 Dec 2026). The team may fix the repo later.
  - The repo returns 404 (not found, even in the browser). `git clone` asks for credentials. Retried on 14 Dec 2026, same result.
  - The owner `williamu04` has no repo named `siagalawu`. A possible match is `simpulwarga`, but that is unconfirmed and not cloned.
  - The form entry has no Juri Kode set. Re-check the URL before the final pass. If it works, fetch it into `source_code/55_williamu04__siagalawu` and score it like the others.

## Notes
- Row 5 (`Mesosfer-AI/SIGAP`) was a 404 earlier and cloned fine later, so it was private or not ready then.
- Row 25 (SRAWUNG): the GitHub repo is private. The source came from the team's Drive link into `source_code/25_drive`.
- Rows 32, 33, 41, 42, 44, 53, 65, 86, 93, 96, 99, 109 came from Drive as `.zip` files; all extracted to `<folder>/<zipname>_extracted/` on 14 Dec 2026.
- Row 50 was fetched as a zip snapshot, not a git repo, because `git clone` timed out.
- Do not store demo-app logins from the sheet in this repo.
- Rows added on 14 Dec 2026 to complete the set: 66 (3 repos `magma-app-my-cuak/magma-apps-{fe,be,mobile}`, found in a Google Doc), 81, 98, 103 (`geosense-app/geosense-app` + `geosense-backend`), and Drive downloads 65, 86, 93, 96, 99, 109 (zips, not extracted; 109 has the demo video/photos removed, only the zip and `page.js` kept).
- Row 2 had an empty clone (only `.git`) and was re-fetched.
- Rows 5 and 25 as noted above. Row 55 is the only one with no source.
