### Trio Unyu (folder 43_phineasoy__Siaga-Geologi-MAGMA-API)
Type: git (shallow, 1 commit)   Parts: static FE (index.html/script.js), second FE (index1.html/index1.js), small Express shim (server.js)   Stack: vanilla JS + Express 5   Commit: ec4bd3b 2026-12-13 21:57 +0700
Aspect: Implementasi
Row: 43 (live 42)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I7,I9,I13,I18,I20 | none | 1 (5+0-5=0, limited to 1) | I7: script.js:4,51 browser calls MAGMA API v2 (vsi.esdm.go.id/data/api/v2), no credentials; I9: no README/docs, no scan result; I13: script.js:120 `catch (e) { /* VONA opsional */ }` drops the error, and the VONA file datavona.js (script.js:6) does not exist; I18: script.js:4 MAGMA base URL hard-coded with no override; I20: index1.html:100 loads app.js, which is not in the source |

Not counted: semgrep found 28 innerHTML hits (script.js, index1.js). All were read, and each one uses esc() or constants, so they are not I10. osv: 0 vulns. gitleaks: 0. Fetch has a timeout (script.js:49, 9 s). Responses are normalised defensively (toArr/pick).
Unlisted: server.js:27 require()s *_node.js files that hold raw JSON, which gives a SyntaxError or `{}`, so every /api route returns 500; cors is used but not in package.json; the committed snapshot fallback shows no data time; apaaja.json is unused; package name is "coba2"; the client has no MAGMA login/Bearer flow.
Flags: CRITICAL-SECURITY (from the I7 rule only: MAGMA API is called from the browser, but no credentials are exposed), NO-HISTORY
Strength: The client fetch layer is sound: timeout, fallback chain, shape normalisation, and output escaping everywhere.
Weakness: No docs, tests, CI, or server hardening. The MAGMA API is called straight from the browser. There are dead or broken parallel pages and a server shim.
Confidence: medium. The score stays at 1 even if I20 is dropped (5+0-4=1).
Not verified: whether the MAGMA v2 endpoints answer unauthenticated browser calls (no network). History not verifiable (shallow clone).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 1 -> 1.** Mistakes now: I7,I9,I18,I20. Practices now: none. Flags: CRITICAL-SECURITY;NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Static front-end index.html + script.js on GitHub Pages (APP_URL https://phineasoy.github.io/Siaga-Geologi-MAGMA-API/). No deploy config file in repo; server.js (Express) is only a local helper per its header comment server.js:1-3 ('node server.js', localhost:3000) and cannot run on GitHub Pages.

- I1: no -> no (same). gitleaks.json = [] ; grep for password/secret/token/api_key in own .js/.html/.json found nothing; no README/docs exist, so no published demo login; client calls MAGMA without credentials (script.js:4-5).
- I13: yes -> no (changed). script.js:120 catch {/* VONA opsional */} discards the VONA load error, but VN is never read after assignment (only script.js:19,111,122,136,165 assign it; no render/evaluate use), so the failure does not change what the user sees. script.js:130/133 sessionStorage cache read/write = best-effort side work. index1.js:203/204 localStorage = side work. server.js:7 optional cors require = setup, not data. Other data catches record the failure: script.js:104 bad++ -> failed list, :109/:110/:119/:121 failed.push, shown at :138-139; index1.js:80 keeps err and rethrows at :82; index1.js:126 logs and shows 'Data contoh' banner :132-133; index1.js:249/264 render an error banner.
- P1: no -> no (same). Deployed part is static GitHub Pages; no own inbound API is deployed. server.js has no rate limiter either.
- P2: no -> no (same). No headers/CSP/CSRF in index.html or any deploy config (none exists); GitHub Pages defaults only. server.js sets none.
- P4: no -> no (same). Deployed static front-end has no central error handler; server.js:52-54 is a per-route try/catch with console.error, no app-level error middleware, and server.js is not the deployed part.
