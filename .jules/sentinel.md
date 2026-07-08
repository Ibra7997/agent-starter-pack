## 2025-02-14 - Fix overly permissive CORS configuration
**Vulnerability:** Fast API CORS middleware configuration used `allow_origins=["*"]`, permitting any domain to access the API.
**Learning:** Hardcoded wildcard `*` for CORS origins is a secure default violation, particularly in template code that acts as the starting point for multiple new applications.
**Prevention:** Dynamic resolution from environment variables like `os.getenv("ALLOW_ORIGINS", "").split(",") if os.getenv("ALLOW_ORIGINS") else []` should be used to enforce explicit origin configuration in Starlette/FastAPI applications.
