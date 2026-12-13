# Aspect: Keberlanjutan dan potensi pengembangan (sheet: Juri Keberlanjutan / Nila Keberlanjutan)

> **DRAFT, kept from draft 4 of `AGENTS.md` (14 Dec 2026).** Not yet converted to the scoring model of `aspects/implementasi.md` (start at 10, 1 point off per mistake). The juror who owns this aspect should review it, then decide the model. Shared rules (inputs, limits, process, output) are in `AGENTS.md`.

## 4.3 Keberlanjutan dan potensi pengembangan
Can this live on after the contest and be run by PVMBG? [P §9] Check: modular design, ease of adding features, scalability (stateless backend, config via env, containerisation or clear deploy path), readiness for real use (config separation, monitoring/logging, update path), maintainability by someone else, licence clarity for hand-over, reliance on proprietary or paid services that block PVMBG from running it, and a roadmap that is credible in the code and not only in the README.

Anchors: 1-2 one-off prototype, hard-coded environment; 3-4 hard to move or extend; 5-6 can be deployed by following docs, extension requires reading much code; 7-8 modular, configurable, deployable, licence clear; 9-10 ready for real use with operations considered.
Reliance on closed services: note it as a flag (`PROPRIETARY`) and in the report. How it affects the score is decided later; do not adjust the score for it now.


## Mistakes (draft)
1. Config hard-coded to one environment (URLs, ports, paths, keys) instead of env/config files.
2. No licence file for the project (PVMBG needs to know it can maintain it) [P §9, KTK §10].
3. No way to deploy or run from the repo (no Dockerfile, scripts, or documented steps).
4. Depends on a service or file that is not in the repo and not documented (private submodule, local-only file, unavailable dataset).
5. No separation between the data/API layer and the UI (MAGMA calls spread through UI code).
