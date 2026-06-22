## YYYY-MM-DD - Overly Permissive CORS Configuration
**Vulnerability:** Found `allow_origins=["*"]` used in FastAPI `CORSMiddleware` in `expose_app.py` and `server.py` within the template paths.
**Learning:** Hardcoding wildcard CORS allows any origin to send cross-origin requests, which can lead to data exposure and other security risks, especially if API tokens are used. It's better to allow configuration via environment variables like `ALLOW_ORIGINS`, with an appropriate fallback.
**Prevention:** Instead of using wildcard `["*"]`, configure CORS to read from environment variables (e.g., `os.getenv("ALLOW_ORIGINS", "").split(",")`) and allow explicit domains, with `["*"]` only as a fallback in development environments.
