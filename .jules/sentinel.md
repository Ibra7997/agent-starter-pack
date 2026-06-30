## 2025-02-28 - Insecure Default CORS Configuration
**Vulnerability:** CORS middleware configured with permissive `allow_origins=["*"]` in FastAPI deployment templates (`agent_starter_pack/deployment_targets/cloud_run/{{cookiecutter.agent_directory}}/server.py` and `agent_starter_pack/deployment_targets/agent_engine/{{cookiecutter.agent_directory}}/utils/expose_app.py`).
**Learning:** Hardcoding `["*"]` in default templates exposes newly scaffolded agents to Cross-Origin Resource Sharing vulnerabilities, allowing any origin to interact with the API by default.
**Prevention:** Always read `ALLOW_ORIGINS` from environment variables, defaulting to `None` or an empty list if unspecified, to force developers to explicitly whitelist trusted origins during deployment.
