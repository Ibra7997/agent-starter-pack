## 2026-07-02 - Optimize Zustand Selectors
**Learning:** Destructuring entire Zustand stores (e.g., `const { logs } = useLoggerStore()`) causes React components to unnecessarily re-render on every state change, even if the consumed properties haven't changed.
**Action:** Always use specific selector functions to subscribe only to the required state updates (e.g., `const logs = useLoggerStore(state => state.logs)`).
