## 2025-05-15 - Prevent Overly Permissive CORS Configurations
**Vulnerability:** Overly permissive wildcard CORS configuration (`allow_origins=["*"]`) hardcoded in FastAPI templates.
**Learning:** Hardcoding wildcards securely compromises origin checks and allows cross-origin requests from anywhere, which shouldn't be default in deployment templates.
**Prevention:** Always read `ALLOW_ORIGINS` from an environment variable and default to `[]` to securely deny all origins when unspecified.
