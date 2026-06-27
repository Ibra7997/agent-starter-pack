## 2024-06-27 - [CORS Misconfiguration]
**Vulnerability:** [Overly permissive CORS configuration allowing all origins (`*`) in FastAPI templates]
**Learning:** [Hardcoded `allow_origins=["*"]` defaults in boilerplate templates can lead to CSRF-like vulnerabilities or data exposure if deployed as-is.]
**Prevention:** [Use environment variables (e.g., `ALLOW_ORIGINS`) to dynamically configure CORS, defaulting to an empty or strict list in production.]