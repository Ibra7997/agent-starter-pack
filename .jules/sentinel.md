## 2025-07-04 - Secure CORS Configuration
**Vulnerability:** Permissive CORS wildcards (`allow_origins=["*"]`) hardcoded in FastAPI templates.
**Learning:** Using permissive CORS allows cross-origin requests from any domain, posing a security risk if the API handles sensitive data or actions.
**Prevention:** Ensure `allow_origins` reads from an environment variable (like `ALLOW_ORIGINS`) and defaults to a restrictive setting when not explicitly configured.
