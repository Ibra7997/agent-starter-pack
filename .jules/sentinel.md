## 2025-06-20 - Hardcoded CORS Configuration
**Vulnerability:** The template code for FastAPI servers in Cloud Run and Agent Engine hardcoded `allow_origins=["*"]` in the CORSMiddleware.
**Learning:** This is a common oversight in template generation, where wildcard origins are used for convenience but introduce significant CSRF risks if deployed. There was actually code lower in the template intended to retrieve the origins from an environment variable, but it wasn't connected to the middleware.
**Prevention:** Ensure that template apps utilize secure defaults (like parsing `ALLOW_ORIGINS` from the environment or defaulting to `[]`) instead of global wildcard entries.
