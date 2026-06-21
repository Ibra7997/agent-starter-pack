## 2024-11-20 - Memoizing the LogEntry Component
**Learning:** The frontend `Logger.tsx` component is heavily rendering `LogEntry` items on every log tick. While standard React optimizations apply, preventing `LogEntry` instances from re-rendering via `memo()` when incoming logs append an item makes a significant impact on streaming performance without needing large architectural shifts.
**Action:** Always evaluate lists of frequently updated/appended components in React apps for memoization opportunities like `React.memo` to avoid re-rendering untouched items.
