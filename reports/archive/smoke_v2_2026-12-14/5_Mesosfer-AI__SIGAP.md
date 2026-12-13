### Mesosfer (folder 5_Mesosfer-AI__SIGAP)
Stack: Rust axum + React TS + Python scripts   Aspect: Implementasi
| Kolom | Mistakes | Practices | Skor (5+min(P,5)-M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P3,P4,P5,P7 | 9 | see reports/facts/5_Mesosfer-AI__SIGAP.json |

Mistakes: {}
Practices: {"P3": "routes/regions.rs:277 province_id validation, typed Deserialize", "P4": "core/error.rs:113 IntoResponse for AppError + tracing::warn/info", "P5": "219 Rust tests + 63 TS tests, tests/bff_integration.rs", "P7": "routes/mod.rs:32 /bff/v1/health"}
Notes: P1 not met: RateLimited in routes/roads.rs:199,213 is an upstream OSM lock; P2 not met: CSP only in swagger test; 128 non-test unwrap() calls in backend/src: UNLISTED; certifi critical only in scripts/requirements-tools.txt (tooling, excluded)
