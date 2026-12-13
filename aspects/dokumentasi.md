# Aspect: Dokumentasi (sheet: Juri Dokumentasi / Nilai dokumentasi)

> **DRAFT, kept from draft 4 of `AGENTS.md` (14 Dec 2026).** Not yet converted to the scoring model of `aspects/implementasi.md` (start at 10, 1 point off per mistake). The juror who owns this aspect should review it, then decide the model. Shared rules (inputs, limits, process, output) are in `AGENTS.md`.

## 4.4 Dokumentasi
Completeness, clarity, ease of use: installation, configuration, usage, architecture, technical requirements, such that a third party can run and extend it. Check the items in 3.5, the AI disclosure, component/licence list, and dependency scan result. Also check **accuracy**: do the instructions match the actual files and commands?

Anchors: 1-2 no README or a template; 3-4 description only, cannot be run from it; 5-6 can be run with some guessing, architecture missing; 7-8 clear install/config/usage, architecture sketch, required disclosures present; 9-10 everything in 3.5 plus architecture, API usage, limits, and contribution/deployment notes, and verified accurate.


## Mistakes (draft)
1. No installation or run instructions [P §6].
2. Instructions do not match the actual files or commands.
3. No explanation of how MAGMA API is used [P §6].
4. No list of components with name, version, source, and licence [P §6, KTK §10].
5. No list of AI assistants used and their purpose [KTK §9].
6. No description of the problem solved or the main features [P §6].
7. No architecture or technology description [P §6].
