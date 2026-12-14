### Langsung Anya Ga Se (folder 32_drive)
Type: drive/zip   Parts: BE (Python stdlib server + MAGMA client) / FE (vanilla HTML/JS served by it)   Stack: Python 3 http.server, vanilla JS   Commit: drive/zip
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4 | 6 | S4: all MAGMA calls in magma.py:24,72-78,88,110,117; no other own file calls the MAGMA host (duel_server.py:258,260,278 use the module). K1 no: only transient duel rooms in memory (duel_server.py:34-35,158-165), user stats in localStorage. K2 N/A (no DB). K3 no: js/data.js:3 is a labelled dated sample (js/side.js:6), replaced by MAGMA cache (duel_server.py:259-262, magma.py:172-190). K4 no: dup_pct=0.0. K5 no: YouTube embed optional (js/app.js:45-46) and alternative named (README.md:107). |

Flags: PROPRIETARY (YouTube embed, not counted: optional + open-source alternative stated at README.md:107)
Strength: one clean MAGMA client module with token reuse, cache and dated/stale labelling; no third-party dependencies.
Weakness: no deploy config, CI, dependency bot, startup config check or monitoring; missing keys fall back silently.
Confidence: high   Not verified: deploy target (Render only described in README.md:89-101, no config file); history (zip).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
