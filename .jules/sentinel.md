## 2026-06-21 - Secure Default CORS Policy
**Vulnerability:** Overly permissive CORS configuration (`allow_origins=["*"]`)
**Learning:** Default templates used permissive CORS policies to ease development but posed a security risk if deployed to production without modification.
**Prevention:** Always default to restrictive CORS policies or require explicit environment variable configuration (`ALLOW_ORIGINS`) to prevent unauthorized cross-origin requests.
