## 2025-07-03 - Secure CORS Configuration
**Vulnerability:** Fast API `CORSMiddleware` was using `allow_origins=["*"]` which is a critical security vulnerability as it allows any domain to make cross-origin requests to the application.
**Learning:** Development defaults like wildcard CORS origins (`*`) must not be pushed to production. Need to load origins from environment variables.
**Prevention:** Always read from environment variables or strict configs when configuring CORS in server deployments, avoiding hardcoded wildcards.
