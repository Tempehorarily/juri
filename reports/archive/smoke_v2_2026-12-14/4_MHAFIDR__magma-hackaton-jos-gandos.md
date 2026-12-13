### Jos Gandos (folder 4_MHAFIDR__magma-hackaton-jos-gandos)
Stack: Node Express + vanilla JS   Aspect: Implementasi
| Kolom | Mistakes | Practices | Skor (5+min(P,5)-M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16 | none | 4 | see reports/facts/4_MHAFIDR__magma-hackaton-jos-gandos.json |

Mistakes: {"I16": "public/scene.js 2542 lines (73% of JavaScript)"}
Practices: {}
Notes: I20 not counted: npm main=index.js unused, start script node server.js exists; server.js has timeout (AbortSignal.timeout), 401/429 handling, type whitelist (server.js:197-199); no logger library (console.log), no tests; committed .claude/ folder: UNLISTED


**Juror ruling (14 Dec 2026):** P4 accepts deliberate console logging with a real central handler: `server.js:227-230` error handler + console logs at `server.js:61,108,176`. Mistakes I16; practices P4. **Final score: 5** (was 4).
