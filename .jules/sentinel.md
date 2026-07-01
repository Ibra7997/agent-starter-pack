## 2025-07-01 - Secure Default CORS Configuration in FastAPI Deployment Templates
**Vulnerability:** Found overly permissive CORS settings (`allow_origins=["*"]`) in FastAPI templates (`server.py` and `expose_app.py`) for cloud deployment targets.
**Learning:** Hardcoding `["*"]` in cloud deployment templates opens any deployed app to cross-origin requests from any origin by default. When providing templates that configure CORS, it's safer to read allowed origins from environment variables or rely on secure defaults, even in sample code.
**Prevention:** Avoid hardcoded permissive wildcard (`*`) for CORS in FastAPI applications and cookiecutter deployment templates; instead, read from an environment variable (like `ALLOW_ORIGINS`) and provide a sane default (like `[]` or explicit domains).
