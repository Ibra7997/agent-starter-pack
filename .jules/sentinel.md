## 2025-03-09 - [Secure CORS Configuration]
**Vulnerability:** [FastAPI applications used a hardcoded permissive wildcard (`["*"]`) for CORS `allow_origins`, potentially exposing APIs to arbitrary cross-origin requests.]
**Learning:** [Hardcoding wildcards for CORS configuration is a common security pitfall. Using `[]` in FastAPI/Starlette securely defaults to denying all origins, whereas returning `None` might not have the same secure default effect.]
**Prevention:** [Always read `allow_origins` from an environment variable (e.g., `os.getenv("ALLOW_ORIGINS")`), falling back to `[]` if not set to ensure a fail-secure stance.]
