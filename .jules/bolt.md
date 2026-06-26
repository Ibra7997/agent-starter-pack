## 2024-10-24 - Avoid destructuring Zustand store
**Learning:** Destructuring entire Zustand stores (e.g., `const { logs } = useLoggerStore()`) causes excessive React component re-renders because the component subscribes to the entire store, not just the destructured state.
**Action:** Always use specific selector functions to subscribe only to required state updates (e.g., `const logs = useLoggerStore(state => state.logs)`).
