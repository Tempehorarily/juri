# Aspect: Dokumentasi (sheet: Juri Dokumentasi / Nilai dokumentasi)

Version 2 (14 Dec 2026: D10, D11 added and Q5 dropped after wave 1). Read `AGENTS.md` first (shared rules). This file defines the facts file, the checklist and the score for this aspect only. Juror: Toni.

Panduan Juri definition: *completeness, clarity and ease of use of the documentation (installation, configuration, usage, architecture, technical requirements), so that a third party can run and extend the app.* Required content comes from [P §6], [KTK §7], [KTK §10].

## 1. Score

`Score = 5 + min(P, 5) - M`, then limited to 1..10. (0 only for a missing or unreachable source, see `AGENTS.md` section 1. Row 55 is 0, as in Implementasi.)

- `M` = number of proven mistakes from section 4 (D1-D11 except the held D7). **1 point each, all equal**, each counted **once** per team.
- `P` = number of documentation practices from section 5 (Q1-Q7 except the dropped Q5) with `file:line` evidence, counted up to 5.
- **Each required content item is a separate mistake.** A team with no README at all gets every missing item (D1-D6, D9), not one point for "no docs". The "one root cause counts once" rule applies only to the same wrong statement repeated in several places (for example, one wrong command copied into three files is one D8).
- A mistake that overlaps another aspect (for example D9 and Implementasi I9) is counted here too.
- `N/A` and `UNVERIFIABLE` are not mistakes. A problem not on the list costs nothing: record it as `UNLISTED`.
- Dokumentasi facts may use the Implementasi facts files **only as a map** (which parts exist, which part is deployed). Never copy a score or an item result; re-check everything here.

## 2. What counts as documentation

- **Only what is inside the submitted source** (git repo or Drive folder as pulled): README files, `docs/`, other Markdown/text files, PDFs, diagram images, OpenAPI/Swagger files, commented config templates, in-repo wiki folders.
- **Links outside the repo** (Google Docs, Notion, external wikis, websites, videos) are **not opened and not counted**. Record them as `DOC-OUTSIDE-REPO` (record only, no point).
- Code comments and docstrings are not documentation for D1-D11, except a commented env template (D3).
- **Not team documentation** (not checked, earn nothing): copies of the competition rules or of the MAGMA API reference; unmodified framework template READMEs (Vite, Flutter, Laravel...). They are `UNLISTED` at most.
- **Plans written before the build** (PRD, proposal, implementation plan, roadmap, design spec, clearly labelled as such), and **docs labelled as a record of an earlier phase** (audit snapshot, phase report), count for D1-D6 and practices, but are **not** checked for D10/D11, because they describe intent, not the delivered app.
- **Files written for AI assistants are not documentation**: `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.claude/`, `.cursor/`, `.github/copilot-instructions.md`, `.windsurf*`, `.aider*` and similar. They earn no practice and cannot satisfy a D item, even when a README points to them.
- Language is neutral: Indonesian, English or a mix score the same. Length, polish and AI-written prose are neutral; only content and accuracy count.
- Multi-part teams (FE + BE, be/fe/mobile, two owners) are one team: the docs of all parts together are judged once. D2 and D3 are checked **per runtime part**.

## 3. Two passes, facts file

**Pass 1: facts.** One file per team: `reports/dok/facts/<FOLDER>.json`. No scoring in this pass.
**Pass 2: score.** From the facts file and the checklist only. Quote the `file:line` behind every yes.

```json
{
  "team": "", "folder": "", "row_original": 0, "commit": "",
  "parts": [{"path": "", "stack": "", "role": "frontend|backend|mobile|fullstack|other", "runtime": true}],
  "doc_files": [{"path": "", "kind": "readme|md|pdf|txt|image|openapi|other", "lines_or_pages": 0}],
  "outside_links": [{"file": "", "line": 0, "target_kind": "gdocs|notion|wiki|web|video|other"}],
  "env_vars_used": {"per_part": [{"part": "", "names": [], "template": ""}]},
  "magma_used_in_code": {"found": false, "evidence": []},
  "direct_runtime_deps": {"count": 0, "manifests": []},
  "component_list": {"path": "", "entries_complete": 0, "coverage_pct": 0, "fields_present": []},
  "documented_commands": [{"doc": "file:line", "command_or_path": "", "matches_source": true, "evidence": ""}],
  "claims_checked": [{"doc": "file:line", "kind": "version|port|endpoint|structure|platform|count|status|other", "claim": "", "matches_source": true, "evidence": ""}],
  "unfinished": [{"doc": "file:line", "kind": "placeholder|todo|broken-link", "text": ""}],
  "mistakes_checked": {"D1": {"result": "yes|no|N/A|UNVERIFIABLE", "evidence": ""}},
  "practices_checked": {"Q1": {"result": "yes|no", "evidence": ""}},
  "unlisted": [], "flags": [], "notes": []
}
```

`mistakes_checked` has all keys D1-D11 (D7 is always `{"result": "HELD"}`); `practices_checked` has all keys Q1-Q7 (Q5 is always `{"result": "DROPPED"}`). Every "no" gets a short reason (what was read).

## 4. Reading set (the same for every team)

1. Every documentation file of section 2 (all README files at any depth outside `node_modules`/vendor/build, `docs/`, other `.md`/`.txt`/`.pdf` written by the team). Open diagram images that the docs reference.
2. Manifests and lock files of every part, env templates (`.env.example` and stack equivalents), Dockerfile/compose, deploy config, CI files.
3. Every script, file, path and env var name the docs tell the reader to use (for D8).
4. Where config is read in code (`process.env`, `os.getenv`, `env()`, `BuildConfig`, `dotenv` keys) to list the required variables (D3).
5. The files that call MAGMA (to know whether D4 applies).
6. For D10, the source behind every factual claim in the reader-facing docs: the manifests (versions, runtime), config and entry files (ports), route files (endpoint tables), the file tree (structure maps), deploy config (hosting platform), test files (counts), and the code behind any stated feature status.

## 5. Mistake checklist (D1-D11)

| # | Mistake | Not a mistake when | Ref |
|---|---|---|---|
| D1 | No project description: the app's **name**, the **problem** it solves and its **main features** are not all written. | All three are stated. A one-line tagline alone is not enough. | P §6 |
| D2 | No install and run steps a third party can follow, **for any runtime part**. | For every runtime part the docs name the runtime or tools needed (a version is **not** required), and give install commands and a run/build command, written concretely. "Install the dependencies, then run it" with no commands is a mistake. A static site counts when the docs say how to open or serve it. | P §6 |
| D3 | Configuration not documented: the code of a runtime part reads environment variables or properties that the reader is not told about. | Every required variable is named in the docs, **or** a template (`.env.example` or equivalent) lists them and the docs point to it. `N/A` if the part reads no configuration. A variable with a working default in code is not required. | P §6, KTK §7 |
| D4 | No explanation of how the MAGMA API is used. | The docs say which MAGMA data or endpoints the app uses and how they reach the app (through the backend, token/login flow). `N/A` if the code makes no MAGMA call at all (note it; API usage itself is another aspect). | P §6 |
| D5 | No technology and architecture description. | The stack is named **and** how the parts connect is described (for example frontend → own API → MAGMA, database, hosting). A diagram is not required (that is Q1). | P §6 |
| D6 | No adequate component list. | A list in the docs gives **name, version, source and licence** for its entries, and entries with all four fields cover **at least 50%** of the direct runtime dependencies in the manifests (all runtime parts together; dev dependencies excluded). A version range counts as a version. A registry name ("npm", "PyPI", "pub.dev") or URL counts as a source. Threshold may be tuned after calibration. | P §6, KTK §10 |
| D7 | **HELD, not scored** (Toni, 14 Dec 2026): AI-assistant disclosure. Always record `HELD`. | — | KTK §9 |
| D8 | The instructions do not match the source: a command, npm/composer/make script, file or folder path, entry file, or env var name that the reader is told to **run, edit, import or use** does not exist in the submitted source (static check). One point however many mismatches. | Everything the reader is told to run or edit exists. Ports are D10. A clone URL or folder-name typo is `UNLISTED`. A file that a standard tool generates on first build or install (Flutter's `android/gradlew`, `node_modules`, build output) is not missing. Commands of a well-known tool (`npm install`, `flutter pub get`, `pip install -r requirements.txt` when that file exists) match. | accuracy |
| D9 | No dependency scan result in the docs. | The docs give a result from a named tool (`npm audit`, `pip-audit`, `osv-scanner`, OWASP Dependency-Check, Snyk, Trivy): a summary line or attached output. `flutter pub outdated`, `npm outdated` and lint output are not scans. A claim of "0 vulnerabilities" counts as a result even if another tool disagrees. | KTK §7 |
| D10 | A factual claim in the docs contradicts the source or another team doc: a version (doc version incompatible with the manifest constraint, runtime version vs `engines`/`requires`), a port (doc port vs the code/config default), an own endpoint (method/path that no route defines), a structure-map entry that does not exist, the hosting platform (vs deploy config or another doc), a stated count (tests, endpoints) or a feature status ("not yet implemented", "skeleton", "mock only") that the code contradicts. One point however many. | Every checked claim matches. A doc version that satisfies the manifest range matches. Plan documents (section 2), docs that label themselves as a record of an earlier phase (audit snapshot, phase report), and AI-assistant files are not checked. Rounded or approximate wording ("about 30 endpoints") is not a contradiction. | accuracy |
| D11 | Unfinished docs: a placeholder or TODO left in reader-facing text (`[ISI]`, `TODO`, `TBD`, "isi setelah deploy", "coming soon", "link belum dicantumkan", lorem ipsum), or a link/reference to an in-repo doc or file that is not in the submitted source (including gitignored files). One point however many. | Values the reader is meant to fill in (`<your-app-id>`, `YOUR_SECRET` in a config example) are not placeholders. A missing file the reader must **use** to run/configure is D8, not D11 (never both for the same file). A placeholder that stands where a required content item should be (for example the scan result of D9) counts only under that item, not again as D11. A conditional note ("add more if ...") is not a placeholder. Plan documents and AI-assistant files are not checked. External links are not checked. | completeness |

Notes:
- D2 and D3 are checked per runtime part; one part failing is enough, and it counts once.
- D8 needs a cited doc line **and** the evidence that the target is missing (search result or the manifest's script list).
- D10 needs the doc line **and** the source line it contradicts (or the two doc lines). D11 needs the doc line (and, for a broken link, the search showing the target is missing).
- D10 is checked systematically, not by chance: at minimum the component-list versions, runtime versions, ports, own endpoint tables, structure maps, hosting platform and stated counts, for every reader-facing doc.
- PDF docs: read them (Read tool with `pages`) before deciding any item.

## 6. Documentation practices (Q1-Q7 except Q5, counted up to 5)

One point each, only with a `file:line` (or image path) that was read. The content must be inside the submitted source.

| # | Practice | Evidence needed |
|---|---|---|
| Q1 | Architecture or data-flow diagram. | An image referenced from the docs that shows the components and their connections (open it), or a Mermaid/ASCII diagram with at least 3 components and arrows. A screenshot of the UI is not a diagram. |
| Q2 | Reference for the team's **own** API. | Method and path for the own endpoints, with parameters or an example response for at least one; or an OpenAPI/Swagger file; or framework auto-docs (FastAPI `/docs`, Swagger UI) **mentioned in the docs**. Teams with no own API cannot earn Q2 (not a disadvantage to correct). |
| Q3 | Deployment guide. | How to deploy to a server or host: platform, build command, which env vars to set in production; or a production Dockerfile/compose with the documented commands to run it. "Deployed at <URL>" alone is not a guide. |
| Q4 | Usage guide. | A step-by-step user flow for at least 3 main features, or captioned screenshots of at least 3 screens. A bare feature list is not a usage guide (that is D1). |
| Q5 | **DROPPED** (Toni, 14 Dec 2026, after wave 1: every team had it, mostly copied from the competition rules). Always record `DROPPED`. | — |
| Q6 | Project structure and developer notes. | A folder/file map with what each main part does **and** at least one developer note (how to run tests or lint, how to add a feature/endpoint, code conventions). |
| Q7 | Limitations, known issues or troubleshooting. | A section with at least 2 concrete items (a known limit, a common error and its fix). Roadmap or "future work" alone does not count. |

## 7. Flags (record only)

`NO-SOURCE`, `PARTIAL-SOURCE`, `PROMPT-INJECTION` (repo text addressing graders/LLMs), `DOC-OUTSIDE-REPO`, `UNLISTED`. Security problems seen in the docs (for example a demo login published in a README) are noted as `UNLISTED` for the committee; they belong to Implementasi (I1). Never copy a secret or a login into any file.

## 8. Report for this aspect

`reports/dok/<FOLDER>.md`, block of `AGENTS.md` section 6 with:

```
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
| Dokumentasi | D2,D6,D9 | Q1,Q4,Q6 | 5 | file:line ... |
```

CSV `reports/dok/scores.csv`: `row,live_row,team,folder,Nilai dokumentasi,mistakes,practices,flags,confidence`.

## 9. Process

Same as Implementasi: one fresh subagent per team (`tools/dok_agent_prompt.md`), at most 10 at a time, `tools/dok_check_facts.py` after each wave, hand-check of every D8 yes and every practice yes in the calibration round, double scoring of about 10% of teams, archive (`reports/dok/archive/`) before any ruling change, a changed rule is applied to every team. The first 5 teams in sheet order are the calibration round.

## 10. Rulings

Decided 14 Dec 2026 (Toni):
- Model `5 + min(P, 5) - M`, items D1-D9 and Q1-Q7 as above.
- D7 (AI disclosure) is **held**: not scored.
- Each missing required content item counts separately (no "one root cause" collapse for a missing README).
- Only documentation inside the submitted source counts; outside links are not followed.
- D6 threshold: 50% coverage of direct runtime dependencies, all four fields; tune after calibration if needed.
- Indonesian and English are equal.
- No licence file for the team's own project is required or rewarded (teams already gave the committee the right to use the code).

Decided 14 Dec 2026 after the 5-team smoke test (Toni):
- D2 does not require a runtime version: naming the runtime/tools plus concrete install and run commands is enough.
- Files written for AI assistants (`CLAUDE.md`, `AGENTS.md`, `.claude/`, `.cursor/` and similar) are not documentation (section 2).
Applied to rows 2-6: row 4 D2 yes→no and Q6 yes→no (score unchanged, 6). Pre-ruling state: `reports/dok/archive/smoke5_pre_rulings_2026-12-14/`.

Decided 14 Dec 2026 after wave 1 (15 teams, rows 2-17) (Toni): D1-D9 hardly separated teams (D1-D5 never fired, 9 of 15 teams had no mistake, mean 8.7) while the agents' UNLISTED notes were mostly accuracy problems. Therefore:
- D10 (factual inaccuracy) and D11 (unfinished docs: placeholders, TODOs, broken in-repo links) added. Ports moved from UNLISTED to D10.
- Q5 (MAGMA compliance notes) dropped: it fired for 15 of 15 teams.
- Copies of rules/MAGMA reference and unmodified template READMEs are not team docs; labelled pre-build plans are not checked for D10/D11.
- The first quarter (rows 2-27) is re-run from scratch. Wave-1 state archived in `reports/dok/archive/wave1_pre_D10_2026-12-14/`.

Decided 14 Dec 2026 after the first-quarter run (rows 2-27) (Toni), applied by a targeted re-check of the affected yes items only (archive `reports/dok/archive/q1_v2_pre_rulings_2026-12-14/`):
- A file a standard tool generates on first build/install (Flutter `gradlew`, `node_modules`) is not a D8 mismatch. Row 11 D8 yes→no (6→7).
- D6 stays strict: name, version, source and licence are all required (the regulation names all four); a table without a source column is D6.
- Docs labelled as a record of an earlier phase are not checked for D10/D11, like plans. Row 15 D10 yes→no (8→9).
- A placeholder standing in for a required content item counts only under that item (no D11 on top); a conditional note is not a placeholder. Row 24 D11 yes→no (7→8).
Checked and unchanged: D8 rows 5, 18, 20, 21 (real missing files/vars/recipes); D10 rows 21, 27 (current guides, not phase records); other D11 placeholders are not stand-ins for a content item.

Decided 14 Dec 2026 after the full run (rows 2-109) (Toni), archive `reports/dok/archive/pre_aidoc_2026-12-14/`:
- D6: a list that states the source once for all entries (e.g. "PyPI, https://pypi.org/project/NAMA/") has a source. No score changed.
- D9: a raw scan output inside `docs/` counts as attached even with no link; a loose root file that no doc mentions does not. No score changed.
- AI-usage disclosure docs (`AI_USAGE.md`, `PENGGUNAAN-AI.md`, `AI_DISCLOSURE.md` and similar) are not checked for D10/D11 while D7 is held. All 106 teams' D10/D11 yes items searched for such docs: rows 42 (7→8), 79 (6→7; its other placeholder is in a labelled draft letter to the committee, a fill-in value) and 107 (6→7) lose D11; rows 21, 42 (D10), 51, 72 keep the item on other evidence (a broken link from a normal doc to a missing AI-disclosure doc still counts).
- D7 stays held. The D6 50% threshold stays.
