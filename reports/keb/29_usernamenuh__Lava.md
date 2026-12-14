### Do'a Ibu Luar Biasa (folder 29_usernamenuh__Lava)
Type: git   Parts: backend (FastAPI), frontend (React/Vite via Nginx), compose services (2x Postgres, Redis, Evolution API)   Stack: Python 3.11 + SQLAlchemy/PostgreSQL; React 19 + TypeScript   Commit: 8ba55cd 2026-12-13 22:28:10 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1 | 6 | S1: docker-compose.yml:2-97 starts backend (:21), frontend (:55), lava-db postgres with volume (:2,:13) and Evolution API + its postgres/redis (:72,:88,:96). K1 no: data in Postgres models (backend/models/*), RAG files on volume (docker-compose.yml:40). K2 no: 19 SQLAlchemy models + create_all (db/session.py:45, main.py:58). K3 no: levels from MAGMA (alert_monitor.py:298-301); "(Siaga)" literals only in labelled admin simulation presets (Notifications.tsx:122,140,354-365). K4 no: dup_pct=0.2. K5 no: Groq/Gemini/OpenRouter optional (ai_config_service.py:263-264, llm_client.py:112-114), Edge TTS alt stated (README.md:270 Piper), Google Translate optional (regional_language.py:459). S4 no: MAGMA calls in magma_client.py:223-246 and magma_auth.py:202 (two files). S2/S3/S5/S6/S7 no. |

Flags: PROPRIETARY (Groq, Google Gemini, OpenRouter, Microsoft Edge TTS, Google Translate; 0 counted). Note: WhatsApp via self-hosted open-source Evolution API, not counted.
Strength: Full compose stack with persistent volumes for every stateful service; all user data in a defined ORM schema; every paid AI service is optional or has a named local alternative.   Weakness: No migrations, no startup config validation, no CI/deploy pipeline, no dependency bot, no monitoring; MAGMA calls split over two files.
Confidence: medium   Not verified: S4 is borderline (auth + client two-file pair, scored no on the literal rule); how the WhatsApp dependency via Evolution/Baileys should be treated under K5 (left uncounted, noted for a uniform ruling); runtime behaviour (static review only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **7** (M: -; P: S1,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
