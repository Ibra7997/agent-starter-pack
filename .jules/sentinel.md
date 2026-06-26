## 2024-05-24 - Overly Permissive CORS Configuration
**Vulnerability:** Fastapi `CORSMiddleware` in `adk_live` generated applications hardcoded `allow_origins=["*"]`.
**Learning:** Found overly permissive CORS policies hardcoded in the generated templates which exposed the backend API to cross-site request forgery and unwanted access from arbitrary origins.
**Prevention:** Always read `ALLOW_ORIGINS` from an environment variable and default to restricted access (empty list or specific origins) if unconfigured, instead of a wildcard. Ensure secure defaults.
