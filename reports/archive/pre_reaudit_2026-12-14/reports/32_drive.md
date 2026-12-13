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
