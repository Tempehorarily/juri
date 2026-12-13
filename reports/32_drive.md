### Langsung Anya Ga Se (folder 32_drive)
Type: zip (Drive)   Parts: Python stdlib backend (duel_server.py + magma.py) + vanilla JS/HTML/CSS frontend   Stack: python, other   Commit: drive/zip
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I10,I13 | P7 | 4 | I10: js/duel.js:85 opponent name concatenated unescaped into innerHTML (semgrep insecure-innerhtml; server only truncates to 14 chars, duel_server.py:56). I13: magma.py:91-92 `except OSError: pass`; js/duel.js:137 `.catch(function(){})` on the answer API call. P7: duel_server.py:257-258 /api/magma/status, :170-171 /api/duel/ping |

Flags: PROPRIETARY (YouTube embed, js/app.js:66; README names self-hosted `<video>` as the alternative)
Strength: Small, clean server-side MAGMA client: env-based keys with a .env.example, timeout=20, login throttled to 1/hour, token reused, cache fallback with logging (magma.py:72-150), static file serving guarded against path traversal (duel_server.py:263-268), no third-party dependencies.
Weakness: No tests, CI, rate limiting, security headers, schema validation or central error handler. One unescaped remote string reaches innerHTML, and some API/data errors are dropped silently.
Confidence: medium   Not verified: I9 judged "no" because the README states there are no third-party dependencies to scan and osv confirms 0 packages, but it is a statement, not a scan tool output (the juror may decide otherwise). I19 is N/A (stdlib only). The JS files have long lines; the other semgrep innerHTML hits were sampled (most go through esc()/h()), not every one was traced.


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 4 -> 5.** Mistakes now: I10. Practices now: P7. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Single part: Python stdlib server duel_server.py (serves API + static frontend) on Render Web Service. README.md:89 '## Deploy online (Render)', README.md:96 'Start Command: python duel_server.py $PORT'. No other deploy config file.

- I1: no -> no (same). reports/tool_output/32_drive/gitleaks.json is []; .env.example:6,8,9 MAGMA_TOKEN/MAGMA_APP_ID/MAGMA_SECRET_KEY empty; magma.py:53-69 keys read from env/magma.env only (magma.env not in tree); grep for password/secret/token in js/html/md/bat finds no credential or demo login (README.md:82,99 only name the variables).
- I13: yes -> no (changed). Old sites re-checked: magma.py:179-180 corrupt cache -> return None -> duel_server.py:260-262 falls through to static js/data.js, which the UI labels as sample data, not live (window.LIVE unset -> js/side.js:6 'Data contoh MAGMA ... bukan status terkini', js/siaga72.js:65, index.html:19), so the failure is visible, not presented as real. magma.py:91-92 token file write (best-effort cache, token kept in memory, magma.py:93). js/duel.js:137 api('answer').catch: no fake result rendered (mine() only called on success); the polled server state (myPick/rev) then shows the real outcome. js/duel.js:56 leave call (cleanup). duel_server.py:45,50 lan_ips helper (LAN URL hint only). js/app.js:3-4 localStorage (UI persistence). MAGMA fetch failure itself is logged and surfaced: magma.py:142-150 print + STATE msg 'memakai cache'.
- P1: no -> no (same). duel_server.py read in full (1-291): no inbound rate limiting on /api/duel/* or static routes; magma.py:30,84 LOGIN_GAP is outbound MAGMA throttling (does not count).
- P2: no -> no (same). duel_server.py:228-234 send() sets only Content-Type, Content-Length, Cache-Control; no CSP/X-Frame-Options/nosniff/HSTS or CSRF guard; Render deploy via README has no header config.
- P4: no -> no (same). Request logging disabled (duel_server.py:225-226 log_message -> pass); print() only in magma.py:94,140,145,149 and startup. No central error handler: Handler.do_GET/do_POST/api (duel_server.py:236-270) have no try/except around handle(); exceptions fall to http.server default (traceback, connection dropped, no consistent error response). handle() returns {'err':...} ad hoc per action, not a central handler.
