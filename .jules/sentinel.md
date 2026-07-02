## 2025-02-24 - CORS Wildcard Vulnerability in FastAPI Templates
**Vulnerability:** Found hardcoded `allow_origins=["*"]` in FastAPI `CORSMiddleware` configuration within Cloud Run (`server.py`) and Agent Engine (`expose_app.py`) deployment targets.
**Learning:** The permissive CORS configuration was statically defined, allowing any origin to make cross-origin requests to the application. This could expose the agent's API to CSRF or data exfiltration attacks if deployed as-is.
**Prevention:** Always configure `allow_origins` to dynamically read from an environment variable (e.g., `ALLOW_ORIGINS`) and provide a secure default or restrictive fallback rather than a blanket wildcard.
