# Aspect: Keberlanjutan dan potensi pengembangan (sheet: Juri Keberlanjutan / Nila Keberlanjutan)

Version 1 (14 Dec 2026). Read `AGENTS.md` first (shared rules). This file defines the facts file, the checklist and the score for this aspect only. Juror: Toni.

Panduan Juri definition: *Potensi aplikasi untuk terus digunakan, dipelihara, dan dikembangkan setelah kompetisi, termasuk kemudahan pengembangan fitur, skalabilitas, serta kesiapan untuk diterapkan dalam penggunaan nyata.*

Each item below names the clause it serves: **[pakai]** kept in use / maintained, **[fitur]** ease of adding features, **[skala]** scalability, **[nyata]** readiness for real use.

## 1. Score

`Score = 5 + min(P, 5) - M`, then limited to 1..10. (0 only for a missing or unreachable source, see `AGENTS.md` section 1. Row 55 is 0.)

- `M` = number of proven mistakes from section 5 (K1-K5). **1 point each, all equal**, each counted **once** per team (K5 too, however many proprietary components).
- `P` = number of practices from section 6 (S1-S7) with `file:line` evidence, counted up to 5.
- `N/A` and `UNVERIFIABLE` are not mistakes. A problem not on the list costs nothing: record it as `UNLISTED`.
- Keberlanjutan facts may use the Implementasi and Dokumentasi facts files **only as a map** (which parts exist, which part is deployed). Never copy a score or an item result; re-check everything here.

## 2. Low overlap with Implementasi and Dokumentasi (design rule)

Toni scores Implementasi and Dokumentasi too. This aspect checks only what those two do not:
- **Not checked here** (already scored elsewhere): hard-coded environment values (I18), missing config template (I2), broken run command or missing module (I20, D8), logic in UI/routes (I15), very large files (I16), lockfiles (I19), install/run/deploy docs (D2, Q3), logging and error handler (P4), health endpoint (P7), test/lint CI (P6), licence of the team's project (not required: teams already gave the committee the right to use the code).
- Every K and S item names its neighbour item and the line between them. **Evidence that only decides an I, P, D or Q item is never enough on its own for a K or S item.**

## 3. Two passes, facts file

**Pass 1: facts.** One file per team: `reports/keb/facts/<FOLDER>.json`. No scoring in this pass.
**Pass 2: score.** From the facts file and the checklist only. Quote the `file:line` behind every yes.

```json
{
  "team": "", "folder": "", "row_original": 0, "commit": "",
  "parts": [{"path": "", "stack": "", "role": "frontend|backend|mobile|fullstack|other", "server_side": true, "deploy_target": "", "deploy_evidence": ""}],
  "user_state": [{"what": "", "where_stored": "memory|local-file|sqlite-file|database|browser|device|external", "evidence": "file:line", "ephemeral_target": false}],
  "database": {"used": false, "engine": "", "query_evidence": [], "schema_evidence": [], "migrations": []},
  "status_data_literals": [{"file": "", "line": 0, "what": "", "shown_as_current": false, "fetch_overrides": false, "evidence": ""}],
  "cpd": {"summary_line": "", "dup_pct": 0.0, "top": [], "vendored_or_generated_in_top": []},
  "proprietary": [{"family": "", "used_at": "file:line", "required": true, "optional_evidence": "", "alt_in_code": "", "alt_stated": "", "approval_claimed": "", "counted": false}],
  "compose": {"path": "", "services": [], "covers_all_server_parts": false},
  "config_validation": {"found": false, "evidence": ""},
  "magma_client": {"magma_call_sites": [], "single_module": "", "outside_calls": []},
  "pipelines": [{"file": "", "steps": [], "builds_or_deploys": false}],
  "dependency_bot": {"found": false, "path": ""},
  "monitoring": {"found": false, "evidence": ""},
  "mistakes_checked": {"K1": {"result": "yes|no|N/A|UNVERIFIABLE", "evidence": ""}},
  "practices_checked": {"S1": {"result": "yes|no", "evidence": ""}},
  "unlisted": [], "flags": [], "notes": []
}
```

`mistakes_checked` has all keys K1-K5; `practices_checked` has all keys S1-S7. Every "no" gets a short reason (what was read).

## 4. Reading set (the same for every team)

1. Manifests and lock files of every part; deploy config (Dockerfile, compose, `vercel.json`, `netlify.toml`, `firebase.json`, `render.yaml`, `railway.*`, `fly.toml`, `app.yaml`, `Procfile`, `wrangler.toml`); CI files (`.github/workflows/`, `.gitlab-ci.yml` ...); `.github/dependabot.yml`, `renovate.json`.
2. Server entry points and every file that **stores** data (writes to memory structures used across requests, files, databases), plus models, migrations and SQL files.
3. Config-loading code (`process.env`, `os.getenv`, `env()`, settings classes, `BuildConfig`).
4. Every file that calls MAGMA (hosts `vsi.esdm.go.id` and `magma.esdm.go.id`, or the configured MAGMA base URL).
5. Data files and constants that hold volcano lists, levels or statuses.
6. Every import or URL of a proprietary service (section 5, K5), and the in-repo docs and comments that mention those services (to find stated alternatives).
7. The PMD CPD output for the team (`reports/keb/cpd/<FOLDER>/`, summary from `tools/keb_cpd_summary.py --detail`).

## 5. Mistake checklist (K1-K5)

| # | Mistake | Not a mistake when | Neighbour / line |
|---|---|---|---|
| K1 **[skala]** | User-created or operator-entered data that the app must keep (subscriptions, reports, accounts, check-ins, broadcast settings, uploaded files) is stored **only** in server process memory (a module-level array/dict/Map used across requests), **or** in local files / a SQLite file on a deploy target with no persistent disk (Vercel/Netlify functions, Cloudflare Workers, a container platform with no volume configured). A restart or a second instance loses or splits it. | It is in a database or object store reached by connection/config; or the local file sits on a target with a persistent volume (VPS, compose volume, mounted disk); or the data is per-device by design (browser localStorage, mobile local DB holding the user's own settings). Caches, tokens, sessions and rate-limit counters are never K1. `N/A` if the app keeps no user data. | None in I/D. |
| K2 **[pakai]** | The app uses a database but the repo cannot recreate it: code queries tables/collections, but there is no schema anywhere (no migrations, no `CREATE TABLE` SQL, no ORM/ODM models that define the tables, no schema/seed file). | Any of those is in the source, for the tables the code uses. Schemaless use that the code creates on first write (Firestore, Mongo without required collections, key-value stores) is not K2. `N/A` if no database. | Not I20 (missing code module). A schema file named in the docs but missing is D8 and also K2. |
| K3 **[pakai]** | Volcano **status/level or activity** values are written as literals in code or data files and shown to users as the current status on the main path (no MAGMA fetch replaces them, or the screen does not say it is a dated demo/static snapshot). Nobody can keep them true after the contest. | Static reference data that does not change (names, coordinates, elevation, hazard-zone geometry, history); a snapshot clearly labelled as demo/static with its date shown; a fallback that is used only when the live fetch fails (that path is judged under I13, not here). | Not I13 (failure fallback), not the MOCK-DATA flag (committee). |
| K4 **[fitur]** | Copy-paste code: PMD CPD (section 8, 100-token blocks) finds duplicated own code of **dup_pct ≥ 2%**. Every change must then be made in several places. | `dup_pct` below 2%, after removing vendored, generated and third-party files that the CPD file filter missed (main session reruns CPD with those excluded). A copy that a **build or sync script in the repo** creates (for example a script that copies the web build into the mobile WebView folder) is generated output and is excluded. A hand-kept copy of own code in two parts (web + mobile WebView, FE + BE types) **is** duplication. | Not I16 (one large file). No I/D item measures duplication. |
| K5 **[nyata]** | A **required** proprietary runtime component has **no open-source alternative**, neither wired in code nor stated in the submitted source. One point however many components. | For every proprietary component: it is optional (code checks its config and disables the feature when unset, other features keep working), **or** an open-source alternative is wired in code (config switch, fallback, layer switcher with an open basemap), **or** an in-repo doc or code comment **names a specific open-source alternative for that component** ("FCM → web-push/ntfy", "Esri tiles → OSM"). A vague "can move to open source later" is not a statement. A link outside the repo is not read. A claimed committee approval is `UNVERIFIABLE`: not deducted, flag `PROPRIETARY-APPROVAL-CLAIMED`. | Not D6 (component list). Implementasi only flagged `PROPRIETARY`. |

> **Rulings R11-R16 (section 11) refine K1, K2, K3, K4 and K5 above; where they differ, section 11 wins.**

### K5 scope (what is a proprietary component)

- **Counted:** closed or hosted services that the team's code calls **at runtime**: map SDKs and tile/geocoding/routing services of Google Maps Platform, Mapbox (incl. `mapbox-gl` v2+ library), Esri/ArcGIS, CARTO, MapTiler, Stadia, Thunderforest; Firebase (Auth, Firestore, FCM, Crashlytics...); push/messaging (OneSignal, Pusher, Twilio, WhatsApp Cloud API, Fonnte, Telegram Bot API); LLM/AI APIs (Gemini/Vertex AI, OpenAI, Groq, OpenRouter, Anthropic...); platform-specific stores (Vercel KV/Blob/Postgres SDK, Cloudflare KV/D1/R2 bindings, Upstash REST SDK); commercial data APIs (OpenWeatherMap and similar); reCAPTCHA.
- **Not counted:** plain hosting (the app deployed on Vercel/Render/Firebase Hosting/Railway with portable code); dev tools, CI, OS, app stores, platform SDKs (Android SDK, Google Play Services location, iOS SDK); public data feeds of government/science bodies (MAGMA, BMKG, USGS, BNPB, InaRISK); OSM tiles and other open-data services (Open-Meteo, Nominatim, OSRM); CDNs serving open-source libraries; fonts; usage analytics; open-source services even when hosted (Supabase, PocketBase, Appwrite, MinIO); a database or cache reached through a standard connection string (Postgres, MySQL, Mongo, Redis URL).
- **Standard protocol with a configurable endpoint = alternative wired in code:** SMTP with configurable host, S3 API with configurable endpoint, an OpenAI-compatible API whose base URL is configurable (Ollama/vLLM can serve it), Redis via URL.
- **Unit:** one product family = one component (Firebase = 1, Google Maps Platform = 1, Gemini/Vertex AI = 1). Record every component in `proprietary` with `counted` true/false; the count goes to the committee note, not the score.

## 6. Practices (S1-S7, counted up to 5)

One point each, only with a `file:line` that was read, wired into the team's own source (not only a README claim or an unused file).

| # | Practice | Evidence needed | Neighbour / line |
|---|---|---|---|
| S1 **[skala]** | One-command multi-service setup: a compose file (or Kubernetes/Helm manifests) that starts **all** server-side parts, with their database if they use one. | The compose file and its service list matched to the parts. Teams with no server-side part cannot earn S1 (not a disadvantage to correct). | Not Q3 (deploy guide). A single Dockerfile is not S1. |
| S2 **[pakai]** | Versioned database migrations. | Migration files in the repo (Laravel, Prisma migrate, Alembic, Django, Drizzle, Knex, Flyway, numbered SQL files) for the tables the app uses. A single `schema.sql` clears K2 but is not S2. Django/Laravel framework default migrations alone do not count. | — |
| S3 **[nyata]** | Configuration checked at startup: required settings are validated when the server or app starts, and it stops with a clear message when one is missing (zod/envalid env schema, pydantic `BaseSettings` with required fields, an explicit check loop that throws/exits). | The validation code and where it runs at startup. A default value in code, a template file, or a check inside one request handler does not count. | Not I2/D3 (template and docs). |
| S4 **[fitur]** | One MAGMA client: **every** own HTTP call to MAGMA (login, token, data endpoints) goes through one module (one file, or one class/folder), and the rest of the code calls that module. | The module and a search showing no other own file calls the MAGMA host. Public MAGMA WMS tile URLs in map layers are not API calls and are ignored. Teams with no MAGMA call cannot earn S4. | Not I15 (layering in general). |
| S5 **[nyata]** | Build or delivery pipeline: a CI workflow file that builds a deployable artefact (Docker image, APK/AAB, web build uploaded as artifact or release) or deploys (Vercel/Firebase/gh-pages/SSH deploy step). | The workflow file and the build/deploy step. A workflow that only tests or lints never counts. A platform's git integration with no file in the repo does not count. | Not P6 (test/lint CI). |
| S6 **[pakai]** | Automated dependency updates. | `.github/dependabot.yml` or a Renovate config covering at least one runtime manifest. | Not I8/I9/D9 (scan results). |
| S7 **[nyata]** | Monitoring beyond logs: metrics, tracing or error tracking wired into the code (Prometheus metrics endpoint, OpenTelemetry init, Sentry/GlitchTip/Crashlytics init with a DSN from config). | The init/registration code. Logging, health/readiness endpoints, usage analytics (GA, Vercel Analytics) never count. | Not P4 (logging + handler), not P7 (health). |

> **Rulings R1-R10 (section 11) refine S1, S3, S4, S5 and S7 above; where they differ, section 11 wins.**

## 7. Flags (record only)

`NO-SOURCE`, `PARTIAL-SOURCE`, `PROMPT-INJECTION`, `PROPRIETARY` (list families, counted or not), `PROPRIETARY-APPROVAL-CLAIMED`, `UNLISTED`. Never copy a secret or login into any file.

## 8. Tool: PMD CPD (K4)

`tools/keb_cpd.sh <slug> <scan_dir>...` inside `nix-shell -p pmd` (PMD 7.28.0, recorded in `reports/keb/tools.json`). Batch: `tools/keb_cpd_all.sh [row...]` (reads `tools/keb_teams.csv`).
- Languages: JS (`ecmascript`), TypeScript, Python, PHP, Dart, Kotlin, Java, Go, Swift, Rust. Files whose first 5 lines say "Code generated ... DO NOT EDIT" are skipped for every team. A copy made by a build/sync script in the team's repo is removed with a per-team path exclude listed in `tools/keb_cpd_excludes.csv` (read by `tools/keb_cpd_all.sh`). Files a lexer skips are excluded from the measure.
- Files: own code only. Excluded: `node_modules`, `vendor`, build/output dirs, `migrations`, `generated`, test dirs and test files, `.min/.bundle/.chunk` files, generated Dart (`.g.dart`, `.freezed.dart`...), `.d.ts`, Blade templates, service-worker files. Files CPD cannot tokenise are skipped and left out of the measure.
- Flags: `--encoding UTF-8 --minimum-tokens 100`, default matching (no ignore options). Also excluded: `config` folders, compiled Flutter web JS (`*.dart.js`, `flutter*.js`).
- Measure (`tools/keb_cpd_summary.py`): `dup_lines` = union of all lines inside any duplicated block, every copy included, overlaps counted once (SonarQube "duplicated lines density" style); `dup_pct = 100 × dup_lines / physical lines of the analysed files`.

## 9. Report for this aspect

`reports/keb/<FOLDER>.md`, block of `AGENTS.md` section 6 with:

```
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
| Keberlanjutan | K4,K5 | S2,S4,S5 | 6 | file:line ... |
```

CSV `reports/keb/scores.csv`: `row,live_row,team,folder,Nila Keberlanjutan,mistakes,practices,flags,confidence`.

## 10. Process

Same as Implementasi and Dokumentasi: CPD for all teams first; one fresh subagent per team (`tools/keb_agent_prompt.md`, task blocks from `tools/keb_task_block.py`), at most 10 at a time; `tools/keb_check_facts.py` after each wave; hand-check of every K yes and every S yes in the calibration round; double scoring of about 10% of teams; archive (`reports/keb/archive/`) before any ruling change; a changed rule is applied to every team. Smoke test: rows 2-27 (25 teams).

## 11. Rulings

Decided 14 Dec 2026 (Toni):
- Model `5 + min(P, 5) - M`, items K1-K5 and S1-S7 as above.
- Low overlap: items already scored in Implementasi or Dokumentasi are not checked again (section 2). Dropped from the draft: hard-coded config (I18), licence file, deploy artefact (D2/Q3/I20), outside dependency (I20/D8), MAGMA calls in UI (I15), large-file share (I16), end-of-life runtime (hardly any team pins one).
- No licence item.
- PMD CPD is added as a pinned tool for K4 (duplication).

Decided 14 Dec 2026 after CPD on all 106 teams (Toni):
- K4 setting A: 100-token blocks, threshold **2%** (9 of 106 teams at or above; median 0.1%). The 50-token / 5% option was rejected: it adds short boilerplate repeats.
- A copy made by a build or sync script in the repo is generated output and does not count; a hand-kept copy does.
- Proprietary components (K5): runtime services only, not hosting, not public data APIs; one product family = one component; optional components and those with an open-source alternative wired in code are not counted; **an open-source alternative named in the in-repo source (docs or comments) for that component also clears it** (reading A). At most 1 point per team; the number of components is recorded for the committee.

Decided 14 Dec 2026 after the full run (Toni, R1-R16; file `reports/keb/rulings_decided_2026-12-14.md`), applied to ALL teams by a targeted re-check of S1, S3, S4, K1, K3, K5 (`tools/keb_recheck_prompt.md`, outputs `reports/keb/recheck/`, merged by `tools/keb_apply_recheck.py`; archive `reports/keb/archive/pre_rulings_2026-12-14/`). K2 (R12) and K4 (vendored third-party files excluded) were applied directly.
- S4 (R1-R5): only the running app counts. Hand-run scripts (R1), image/legend file downloads (R2) and the public MAGMA WMS, browser or proxied (R3), are ignored. A client split over several files counts as one when no other file calls MAGMA (R4). Checked per team: separate clients in different parts = no (R5). A running app with no MAGMA call cannot earn S4.
- R6: K4 threshold line unchanged.
- S1 (R7): one service is fine when it is the only server-side part; a database server must be started by compose AND wired to the app.
- S3 (R8): a startup check that stops on an invalid value counts even when every setting has a default; a generic stop message counts. Typed settings (pydantic and similar) count; plain `int()` casts do not.
- R9, R10: S5/S7 calls kept as they were (S7 needs a real metrics/tracing/error-tracking integration).
- K1 (R11): only records (not a flag, log or cache), and only on the part that is deployed live (deploy config in the repo); a non-live alternative path does not count.
- K2 (R12): a missing schema whose root cause is already deducted in Implementasi (missing module) or a part never submitted is not deducted again.
- K3 (R13): hard-coded levels on a main screen with no visible sample/demo/archive/backup/offline label count, even as a fallback or default mock mode; a visible label clears it ("labelled fallbacks stay no").
- K4 (R14): hand-kept copies of data/mock files count like code. (R15): the standard CPD lexers stay; the JS lexer misses some duplicates, noted for the committee.
- K5 (R16): counted only if required AND no open-source alternative is mentioned anywhere in the repo. Map layers: cleared when an open layer of the same kind is used anywhere in the app or named in the repo. A free public non-open-source alternative clears it; an SDK inside a library is not counted; a proprietary label overlay on an open basemap is not required; a store used as a cache still counts if needed; Gmail SMTP with a fixed host counts.

Decided 14 Dec 2026 after the re-check (Toni, Q-A to Q-E in `reports/keb/rulings_open_2026-12-14.md`), applied to all teams:
- Q-A S4 strict: the client is MAGMA-named files/folders or one shared MAGMA request function; a domain module (hazard, geo, KRB, location, feed) building its own MAGMA request is another caller.
- Q-B K3: count only what the live deploy shows. Levels that appear only in a default mock/fixture mode, or a seed shown only before live MAGMA access is first set up (or mock refused in production), are not K3. Unlabelled levels shown when a live fetch fails still count (R13).
- Q-C S4: a running app with no MAGMA call does not earn S4, even with one clean client used by scripts.
- Q-D K5: the map-layer reading (open layer used in the app clears a proprietary map layer) wins over the earlier per-row answer.
- Q-E S3: R8 as written (typed settings yes, plain casts no).
- S4 is kept although it fires for most teams.
