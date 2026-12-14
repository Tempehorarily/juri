### Rintis Kode (folder 3_akhdansh1__siagamagma)
Type: git   Parts: BE (FastAPI) + mobile (Android Kotlin/Compose)   Stack: Python 3.12 FastAPI/httpx/pydantic-settings; Kotlin, Retrofit, osmdroid   Commit: 042f769 2026-12-13 08:17:15 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 | S3: backend/app/config.py:52-56 (live mode without MAGMA_APP_ID/SECRET_KEY raises a clear error), run at startup in backend/app/main.py:45 (uvicorn factory, backend/Dockerfile:13). S4: all MAGMA HTTP calls in backend/app/magma_client.py:74,125,162,182; sources.py calls only MagmaClient; Android calls only the own backend (AppContainer.kt:30). K1 no (server holds only token/cache/rate-limit state; user settings per device, SettingsStore.kt:18-34). K2 N/A (no DB). K3 no (level literals only in labelled sample data, schemas.py:15, Components.kt:259-263; live mode fetches MAGMA). K4 no (CPD dup_pct=0.0). K5 N/A (osmdroid + OSM tiles, MapScreen.kt:52,62; local notifications, no Firebase). |

Flags: none (no proprietary components)
Strength: one clean MAGMA client module with config validated at startup; fully open-source stack (osmdroid/OSM, local notifications).
Weakness: no compose, no CI build/deploy pipeline, no dependency bot, no monitoring beyond logs and /health.
Confidence: high   Not verified: runtime behaviour (static review); how the live deployment sets MAGMA_MODE (default is mock, labelled).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
