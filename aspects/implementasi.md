# Aspect: Kualitas implementasi teknis (sheet: Juri Implementasi / Nilai Implementasi)

Draft 2 (14 Dec 2026, after the 10-team smoke test). Read `AGENTS.md` first (shared rules). This file defines the facts file, the checklist, and the score for this aspect only.

Panduan Juri definition: *quality of technical implementation, including code structure, system architecture, efficiency, stability, error handling, security, and ease of maintenance.*

## 1. Score

`Score = 5 + min(P, 5) - M`, then limited to 1..10. (0 only for a missing source, see `AGENTS.md` section 1.)

- `M` = number of mistakes from section 4 that you can prove. **1 point each, all equal.** Each mistake counts **once** per team, however many places it happens.
- `P` = number of maturity practices (section 5) with evidence, counted up to 5. A team needs 5 practices and no mistakes for a 10. A typical team with 3 practices and 1 mistake gets 7.
- A mistake that is not on the list costs nothing. Write it in the report as `UNLISTED` so the juror can decide whether to add it for everyone.
- `UNVERIFIABLE` is not a mistake. A check that cannot apply to the stack is `N/A`, also not a mistake.
- Mistakes that another aspect also counts (e.g. client-side MAGMA credentials) **are counted here too**. Each judge scores their own aspect.

## 2. Two passes

**Pass 1: facts.** One facts file per team: `reports/facts/<team-slug>.json`. Fill it from the source and the pinned tool outputs only. No scoring in this pass.
**Pass 2: score.** Use the facts file and the checklist only. Quote the fact or `file:line` behind every mistake. If a fact is missing, go back to pass 1. Do not guess.

Use a **fresh context for each team** (one subagent per team, same instructions). Do not carry opinions from earlier teams. After all teams are scored, run the outlier review (section 7).

### Facts file fields

```json
{
  "team": "", "folder": "", "row_original": 0, "commit": "",
  "parts": [{"path": "", "stack": "node|python|php|kotlin|flutter|go|java|other", "role": "frontend|backend|mobile|fullstack|other"}],
  "size": {"own_code_files": 0, "own_code_lines": 0, "generated_or_vendored_excluded": []},
  "largest_files": [{"path": "", "lines": 0}],
  "tests": {"present": false, "files": 0, "covers_core_logic": false},
  "ci_or_lint": {"ci": false, "lint_or_format_config": false},
  "lockfile": {"present": false, "paths": []},
  "env_template": {"present": false, "path": ""},
  "secrets": {"tool": "gitleaks", "hits": [{"file": "", "line": 0, "kind": "", "real_or_placeholder": ""}]},
  "client_side_magma": {"found": false, "evidence": []},
  "public_admin_routes": [{"path": "", "evidence": ""}],
  "public_upload_routes": [{"path": "", "evidence": ""}],
  "input_validation": {"where": [], "upload_limits": "none|type|size|both|n/a"},
  "outbound_calls": [{"file": "", "line": 0, "timeout": true, "error_handled": true, "response_checked": true}],
  "empty_catch_sites": [{"file": "", "line": 0}],
  "architecture": {"layers_present": [], "data_logic_inside_ui_or_routes": false, "evidence": []},
  "hardcoded_env_values": [{"file": "", "line": 0, "value_kind": ""}],
  "junk_committed": [{"path": "", "kind": ""}],
  "entry_points_resolve": {"ok": true, "broken": []},
  "semgrep": {"rules_version": "", "findings": [{"rule": "", "file": "", "line": 0, "severity": ""}]},
  "osv": {"db_version": "", "high_or_critical_direct": [{"package": "", "id": ""}]},
  "demo_url_scheme": "https|http|none",
  "docs_dependency_scan_present": false,
  "notes": []
}
```

Never put secret values in the facts file. Use `file:line` and `kind` only.

## 3. Reading set (the same for every team)

"Substantial but equal": read at least these, for every team. Read more where a checklist item needs it.

1. README and any `docs/`.
2. Manifest and lock files, `.env*` templates, Dockerfile, CI files.
3. Every entry point (server start file, app main, route/router files).
4. Every file that calls MAGMA or any outbound HTTP.
5. Every file that handles auth, admin, or upload.
6. The 5 largest own-code files.
7. Test files (names, and a sample of contents).

Exclude from "own code": `node_modules`, `vendor`, build output, generated files, lock files, copied template boilerplate with no changes. Record what was excluded.

## 4. Mistake checklist (20 items)

Each item is yes/no with evidence. Run **all 20 for every team**.

### Security
| # | Mistake | Ref |
|---|---|---|
| I1 | Real credential in the source tree (gitleaks hit that is not an obvious placeholder), including a real non-placeholder password or account login hard-coded in client code (for example an auto-provisioned shared demo account). A real working demo login (email + password for the live app) published in the repo, e.g. in README/docs, also counts: the safe channel for demo logins was the Google Form, not a public repo. Browser-side keys that are public by design (map tiles/Cesium Ion/Mapbox `pk.`, Firebase web config, analytics IDs) are **not** I1; server secrets, private keys, DB credentials and passwords are. | KTK §7 |
| I2 | No config template (`.env.example` or the stack equivalent, section 6). | KTK §7 |
| I3 | Admin function reachable without authentication. | KTK §7 |
| I4 | File upload reachable without authentication. | KTK §7 |
| I5 | User input or uploads not validated (no type/size limits, no checks on query/body fields used in logic or queries). | KTK §7 |
| I6 | Online demo URL in the sheet row is `http://` (not HTTPS). | KTK §7 |
| I7 | MAGMA call, App ID, Secret Key, or token in client-side code (browser or mobile app). Loading MAGMA's **public** WMS map tiles/legends with no credentials is **not** I7. | KTK §2 |
| I8 | A high/critical known vulnerability (pinned `osv-scanner` data) in a package of the **runtime** manifests or lockfiles, **direct or transitive**. Dev-only files (`requirements-dev*`, `devDependencies`, build or tooling scripts) are excluded. One point however many packages. | KTK §7 |
| I9 | No dependency scan result in the documentation. | KTK §7 |
| I10 | A high-severity semgrep finding for injection, unsafe deserialisation, or disabled TLS/cert checks, or debug mode / wildcard CORS with credentials in deployed config. | KTK §7 |

### Engineering
| # | Mistake | Ref |
|---|---|---|
| I11 | A call to MAGMA or another external service has no error handling (unhandled failure can crash or blank the app). | stability |
| I12 | Outbound HTTP calls have no timeout: at least one own call to an external service (any product part, incl. browser/mobile and operator CLI/ingest tools) without an explicit or finite default timeout. No exception for rare, fallback or optional calls. Calls to the team's own backend, tests, one-off dev scripts and vendor SDKs are excluded (details: `tools/i12_prompt.md`). | stability |
| I13 | Errors swallowed **so that a failure is hidden**: a catch in a data/API/service path that discards the error with no log, no record and no visible error state, **and** as a result the user or API client gets empty, default, stale or fake data presented as if it were real (e.g. MAGMA call fails and the app shows "no activity"; endpoint returns `[]`/200 after an upstream error). Not I13: best-effort side work whose failure does not change what the user sees (cache write, analytics, cleanup, optional enrichment, closing a stream); a fallback that logs or shows the error; a catch that re-throws or returns an error status. | error handling |
| I14 | External response used with no check of its shape (direct field access that fails on null/missing data). | stability |
| I15 | Data or business logic sits inside UI components or route handlers, with no separate data/service layer. | structure |
| I16 | A single own-code logic file over 800 **code lines** (scc code lines: no blanks, no comments), written in a language that makes up at least 25% of the team's own code lines (the 25% is the language's share, not the file's). Excluded: tests, data/translation tables, generated files, vendored libraries. | structure |
| I17 | Build output or junk committed: `node_modules`, `dist`/`build`/`target`, a built APK/binary, archives that duplicate the source, IDE folders, logs. Demo videos, documentation PDFs, and data assets the app reads are **not** junk. | maintenance |
| I18 | Environment-specific values hard-coded in non-test code with no way to override them: the team's own backend URL, the MAGMA base URL, other hosts that differ per deployment, absolute local paths. A deliberate host allowlist (the server refuses other hosts) is not I18. Fixed public third-party endpoints (OSM tiles, Overpass, BNPB GIS, attribution/source links), default listening host/port, and values read from env/config with a fallback are **not** mistakes. | maintenance |
| I19 | No lockfile or version pinning for dependencies (cannot rebuild the same thing). Checked **per runtime part**: one part without lock/pins (e.g. a Python backend with only `>=` ranges) is enough. | maintenance |
| I20 | A script (`start`, `build`, `test`), Docker `CMD`, or run command documented in the README points to a file or command that does not exist, **or** an entry point imports an own-code module/package missing from the submitted source (for example excluded by `.gitignore`), so it cannot start. An unused metadata field (for example npm `main`) is not counted. | stability |

Notes:
- I1, I3, I4, I7 are also raised as flags (`CRITICAL-SECURITY`, `AGENTS.md` section 6).
- A team with no backend (static app) can be `N/A` on items that need one (I3, I4, I11 to I13). That is allowed and is not an advantage to correct.
- Efficiency has no separate item. Waste that matters (repeated identical external calls per request, no cache) is counted in I11/I14 only if it breaks stability. Otherwise it is `UNLISTED`.

## 5. Maturity practices (P, counted up to 5)

One point each, only with `file:line` evidence of the practice **actually wired into the team's own code** (not only listed in a dependency file or a README). The same 7 for every stack (equivalents in section 6).

| # | Practice | Evidence needed |
|---|---|---|
| P1 | Rate limiting on the team's **own inbound API** (not the handling of MAGMA's limits), covering the general API routes **of the deployed part**. A limit only on login does **not** count. | middleware/dependency applied to routes |
| P2 | Security headers or CSRF protection on the team's own responses, set in app code or in deploy config that is actually used. An optional template marked untested does **not** count. | headers set, or CSRF guard applied. The framework default alone does not count. |
| P3 | Schema validation of request input (typed models, validator library, bounds on query parameters). | models/schemas used by the route handlers |
| P4 | Logging **and** a central error handler (consistent error responses, not `console.log` alone). Both are required. Deliberate console logging (request log, errors logged in the handler) counts as logging when a real central handler exists; scattered `console.log` without a central handler does not. | logger use and a global handler |
| P5 | **Real tests** (definition below). | test files and counts |
| P6 | CI that runs the tests or a linter. | workflow file with the test/lint step |
| P7 | Health or readiness endpoint. The framework default (for example Laravel `/up`) counts if it is enabled. | route/config |

### Real tests (P5)
All three must hold:
1. At least **5 test cases** (`it`/`test`, `def test_`, `#[test]`, `@Test`, `testWidgets`, `func Test...`) in files that are not framework template examples (`ExampleTest`, `widget_test.dart` from the generator, `sample.test`).
2. The tests **call the team's own code** (imports or invokes modules from the repo) and have **assertions** (`expect`, `assert`, `assertEquals`...). At least 10 assertions in total.
3. Not only trivial assertions (`assertTrue(true)`, `expect(1+1, 2)`) or snapshot files with no checks.
Count test cases and assertions in the facts file. Tests that only exist and are never wired to run (no script, no CI) still count for P5; wiring is P6.

## 6. Stack equivalents

All stacks answer the same 20 items. Only where to look differs.

| Item | Web / Node | Python | PHP | Android (Kotlin/Java) | Flutter / Dart | Go / other |
|---|---|---|---|---|---|---|
| I1 files to scan | `.env*`, `config/`, `*.json`, `vite/next config` | `.env*`, `settings.py`, `config/` | `.env`, `config/*.php` | `local.properties`, `gradle.properties`, `strings.xml`, `google-services.json`, `build.gradle` | `.env`, `lib/**/config*.dart`, `--dart-define` files | `.env*`, `config/*` |
| I2 template | `.env.example` | `.env.example` | `.env.example` | `local.properties.example` or documented property names | `.env.example` or documented `dart-define` names | `.env.example` |
| I3/I4 routes | Express/Fastify/Next route files | Flask/FastAPI/Django views | routes/controllers | N/A (client) unless it ships a server | N/A unless it ships a server | handlers/mux |
| I5 validation | zod/joi/validator, manual checks | pydantic/marshmallow/forms | validation rules/Form Requests | input checks before use / file picker limits | form validators / checks | binding/validator pkg |
| I7 client side | browser bundle, `NEXT_PUBLIC_*`, `VITE_*` | N/A (server) unless templated into JS | blade/JS inline | any MAGMA host call in the app | any MAGMA host call in the app | N/A (server) |
| I12 timeout | `axios timeout`, `AbortController` | `requests(timeout=)`, `httpx` | Guzzle `timeout` | OkHttp `callTimeout` / Retrofit client | `http`/`dio` timeout | `http.Client{Timeout}` |
| I13 swallow | `catch {}` | `except: pass` | empty `catch` | empty `catch` | empty `catch` | `_ = err` |
| I19 lockfile | `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock` | `requirements.txt` with pins, `poetry.lock`, `uv.lock` | `composer.lock` | Gradle version catalog or pinned versions | `pubspec.lock` | `go.sum` |
| I20 entry | `scripts.start/build` | `Procfile`, `manage.py`, `main.py` | `public/index.php` | `AndroidManifest.xml` main activity | `lib/main.dart` | `main` package |

A team with several parts (frontend + backend + mobile) is checked part by part. A mistake found in any part counts once for the team.

## 7. Outlier review (after all teams)

1. Sort all scores. List the top 10 and bottom 10 with their mistake lists.
2. Check that every score of 9-10 and of 1-3 has the facts to back it.
3. Compare 5 pairs of teams with the same score but very different code size. If the pair looks unfair, find which checklist item is too weak or too strong and report it to the juror. Do **not** silently change scores.
4. If the checklist changes, re-score **every** team from the saved facts files with the new list. Never apply a changed rule to only some teams.

## 8. Pinned tools

Static analysis only; the tools read files and never run the submitted code.

- `nix-shell -p gitleaks semgrep scc osv-scanner` (also `trufflehog`, `cloc` available).
- Record in `reports/tools.json`: the nixpkgs revision, each tool's version, the semgrep rules commit, and the date of the `osv-scanner` offline database.
- Semgrep rules: fetched once, kept in `tools/semgrep-rules` at a fixed commit, used offline for every team.
- `osv-scanner`: download the offline database once, then scan every team offline against the same data.
- Same command and flags for every team. Save raw outputs to `reports/tool_output/<team-slug>/`.
- Tool output is evidence, not a verdict. A hit that is a test fixture or placeholder is recorded as such and is not a mistake.

## 9. Report for this aspect

Use the block in `AGENTS.md` section 6 with these rows:

```
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
| Kualitas implementasi teknis | I1,I7,I13 | P3,P4,P5 | 5 | file:line ... |
```

## 10. Open points for this aspect

Decided 14 Dec 2026 (Toni): panicking shortcuts (`unwrap()`, `!!`, Dart `!`) stay `UNLISTED`; AI-tool folders (`.claude/`, `.cursor/`, `.aider*`) are not I17 junk; a docs claim of a clean scan that osv contradicts costs no extra point (I8 covers it).
Decided 14 Dec 2026 after re-running rows 7-11 (Toni): I16 counts scc code lines; I18 narrowed to environment-specific values (public third-party endpoints excluded); I20 includes an own module imported by an entry point but missing from the source; I1 includes a real password/login hard-coded in client code; P4 accepts deliberate console logging with a real central handler.
Decided 14 Dec 2026 after smoke test v3 (Toni): public MAGMA WMS tiles in the client are not I7; I13 is strict (any silent discard in data/API/service code, deliberate or not); row 25 is scored from the full zip in the team's own Drive folder; P1 needs a limit on the general API (login-only does not count); P2 needs headers in app code or in deploy config actually used; a deliberate host allowlist is not I18; I19 is checked per runtime part.
Decided 14 Dec 2026 after smoke test v4 (Toni): I13 narrowed to a swallow that hides a failure (user/API client gets empty, default or fake data as if real; best-effort side work excluded); runtime practices P1, P2 and P4 count only in the part that actually runs the live app (deploy config: railway.json, vercel.json, render.yaml, Procfile, the Dockerfile/compose the deploy uses; if no deploy config exists, any runnable part wired up counts, noted in the evidence); browser-side keys that are public by design are not I1; a real working demo login published in a public README/docs is I1 (the safe channel was the Google Form).


1. Are the thresholds right (I16: 800 lines and 25%; P5: 5 test cases, 10 assertions)?
2. Base 5 and cap 5 on P: does the spread look fair after the calibration round?
3. Are any of the 20 mistakes too common or too rare, or any practice too easy?
4. Rate limiting (P1), security headers (P2) and a central error handler (P4) are hard to find with grep. Each needs a human-checked `file:line`.
Decided 14 Dec 2026 after the full run (Toni): I16's 25% condition is the language's share of the team's own code, not the file's share of its language. Rows 2-54 had been scored with the other reading; I16 was re-checked for every team with `scc --by-file` and 23 teams gained I16 (rows 5, 7, 8, 12, 15, 18, 21, 22, 28, 29, 30, 31, 33, 36, 37, 42, 44, 48, 49, 50, 51, 52, 90). Excluded as data/generated/vendored: rows 43, 53, 68, 101.
Decided 14 Dec 2026 after double-scoring the top teams (Toni): I12 is strict. Any own outbound call to an external service without a timeout counts, including rare, fallback and optional calls. I12 was re-audited for every team with `tools/i12_prompt.md` (outputs `reports/i12/`, merged by `tools/apply_i12.py`).
I12 sweep result (14 Dec 2026): I12 fires in 35 of 106 teams (was 27); 9 scores changed (9, 25, 45, 49, 72, 81, 92, 95, 102). Two clarifications made during the sweep and applied to all teams: (a) a manual MAGMA login/token helper run by hand is not I12 (rows 23 and 59); (b) Toni ruling: a tile/CDN request passed through by a service worker or per-tile map protocol is NOT I12 (rows 25, 45, 49, 81, 95, 102 set back to no); a loader whose result the team's feature awaits (DEM loader, offline package download, model download) IS I12 (rows 72, 92, 13). Net: I12 fires in 29 teams; 3 scores changed by the sweep (9, 72, 92).
