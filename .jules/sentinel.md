## 2025-06-25 - [Hardcoded CORS Origins]
**Vulnerability:** [Hardcoded allow_origins=["*"] in Cloud Run and Agent Engine servers]
**Learning:** [Overly permissive CORS configuration exposes the API to requests from any origin, which is a security risk. Using environment variables allows restricting access appropriately in different environments.]
**Prevention:** [Always use environment variables for allow_origins instead of hardcoding "*"]
