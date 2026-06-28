## 2024-10-24 - Overly Permissive CORS Configuration
**Vulnerability:** Fast API CORSMiddleware in agent template `server.py` was hardcoded to allow `allow_origins=["*"]`.
**Learning:** Hardcoded wildcard values for origins are insecure by default. Even in a starter pack/template, default security measures should follow best practices by relying on explicitly defined variables, reducing the risk of unintentionally exposing the API.
**Prevention:** Rely on dynamic environment variables like `ALLOW_ORIGINS` to specify allowable origins in development or production. Default securely to an empty list or strict local dev URL instead of a wildcard.
