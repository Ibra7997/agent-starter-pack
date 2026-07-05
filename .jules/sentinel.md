## 2025-07-05 - Fix Overly Permissive CORS Configuration
**Vulnerability:** Found `allow_origins=["*"]` and `allow_origins = None` (which defaults to permissive in some contexts) hardcoded in FastAPI applications and deployment templates (`server.py`, `expose_app.py`, and documentation).
**Learning:** Hardcoding wildcards (`*`) for CORS allows any origin to interact with the API, creating a significant security risk (e.g., CSRF or data exfiltration).
**Prevention:** Always use dynamic configuration for `allow_origins` via environment variables (e.g., `os.getenv("ALLOW_ORIGINS", "").split(",") if os.getenv("ALLOW_ORIGINS") else []`). An empty list securely denies all origins by default.
