### teman teman (folder 88_wuriarynt__MAGMA_API_Project)
Type: git   Parts: one Streamlit app (fullstack) + hand-run MAGMA refresh scripts   Stack: Python / Streamlit / Plotly   Commit: 792a78c 2026-12-13 23:59:17 +0700
Aspect: Keberlanjutan (row 88, live row 87)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4 | 6 | S4: src/magma_client.py:11,27,141 is the only file calling MAGMA; the scripts import get_data (export_data.py:5, download_ven_all.py:6, fetch_extra.py:11, check_ven_coverage.py:6) |

Mistakes: K1 N/A (no user data kept; only cache/token/export writes). K2 N/A (no database). K3 no: the status comes from a committed API snapshot (data/var_data.json:7), but it is labelled with dates on the default path (tampilan/beranda.py:122 report date; beranda.py:38 and peta.py:29 "status resmi saat data diambil"; beranda.py:264 "Data tidak diperbarui otomatis"; app.py:70-71 stale warning). K4 no (CPD dup_pct=0.0, 0 duplications, 33 files). K5 N/A (OSM tiles via Plotly, komponen.py:44; WhatsApp is only a wa.me share link, darurat.py:103).
Practices not met: S1 (no compose); S2 (no database); S3 (the src/config.py:13-14 check runs only in the hand-run scripts, never on app start); S5 (no CI); S6 (no dependency bot); S7 (no monitoring).

Flags: none. Proprietary families: none.
UNLISTED: data/var_meta.json is not committed, so the "Status resmi diambil" time in the sidebar falls back to the file mtime (src/var_service.py:72-73), which can make an old snapshot look fresh.
Strength: clean, non-duplicated code; one MAGMA client module, plus a refresh script for the snapshot (src/export_data.py).
Weakness: the live app shows a static snapshot with no automatic refresh, and there is no setup or ops tooling (compose, CI, dependency bot, monitoring).
Confidence: medium (K3 rests on the dated labels; S3 is a 1-point call: if a fail-fast check in the hand-run scripts counts, the score is 7).
Not verified: the actual deploy target (no deploy config); how often the snapshot is refreshed after the contest.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:yes>no, K3:no>yes.
- Score now: **4** (M: K3; P: -). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
