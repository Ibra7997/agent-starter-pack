## 2025-10-31 - [Prevent exception trace leakage in websocket handlers]
**Vulnerability:** [Exception messages (potentially containing stack traces) leaked via WebSockets directly to clients]
**Learning:** [Raw unhandled exceptions should never be passed down via the wire]
**Prevention:** [Log raw errors locally on server side via logging frameworks, and only send non-sensitive, generic string error messages back down to the client over WebSockets (e.g. `An internal error occurred`).]
