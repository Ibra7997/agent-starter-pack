## 2025-02-18 - Overly Permissive CORS Configuration
**Vulnerability:** FastAPI templates (`server.py` and `expose_app.py`) had hardcoded `allow_origins=["*"]`, allowing any website to make cross-origin requests to the API.
**Learning:** Default cookiecutter templates must not use permissive wildcards (`*`) for CORS in production deployments.
**Prevention:** Use an environment variable like `ALLOW_ORIGINS` to dynamically load allowed origins, falling back to a restrictive default (e.g. empty list).
