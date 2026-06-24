## 2024-06-25 - React Context and Performance
**Learning:** `useLoggerStore` using Zustand does not seem to have the performance drawbacks of Context since it limits renders using standard Zustand logic. However, the `SidePanel` component passes inline objects or unmemoized functions which might cause unnecessary re-renders. More importantly, when filtering logs, `logs.filter(filterFn)` is done during render in `Logger.tsx`. This is an O(N) operation per render where N is the number of logs.
**Action:** Let's memoize the filtered logs using `useMemo` in `Logger.tsx` to prevent filtering on every re-render (e.g. when other state changes in Logger or parent component forces re-render). Actually, looking at `Logger.tsx`, it calls `useLoggerStore` but doesn't do much else, so re-renders only happen when `logs` or `filter` changes.

Another potential issue is in `App.tsx` or `SidePanel.tsx`. In `SidePanel.tsx`:
```tsx
  // listen for log events and store them
  useEffect(() => {
    client.on("log", log);
    return () => {
      client.off("log", log);
    };
  }, [client, log]);
```
Wait, the `log` function returned by `useLoggerStore()` changes every time? No, in Zustand it's stable. But the bigger issue is that `logs` array is retrieved via `const { log, logs } = useLoggerStore();` in `SidePanel.tsx`. This means `SidePanel` re-renders EVERY TIME a new log is added!
`SidePanel` is a huge component with video rendering loops, canvas drawing, etc. We should only subscribe to `log` function and not `logs` array in `SidePanel.tsx` except where needed, or extract the log scrolling logic to the `Logger` component so `SidePanel` doesn't re-render!

In `SidePanel.tsx`:
```tsx
  const loggerRef = useRef<HTMLDivElement>(null);
  const loggerLastHeightRef = useRef<number>(-1);
  const { log, logs } = useLoggerStore();
```
`logs` is only used here:
```tsx
  //scroll the log to the bottom when new logs come in
  useEffect(() => {
    if (loggerRef.current) {
      const el = loggerRef.current;
      const scrollHeight = el.scrollHeight;
      if (scrollHeight !== loggerLastHeightRef.current) {
        el.scrollTop = scrollHeight;
        loggerLastHeightRef.current = scrollHeight;
      }
    }
  }, [logs]);
```
And:
```tsx
  <div className="side-panel-container" ref={loggerRef}>
    <Logger
      filter={(selectedOption?.value as LoggerFilterType) || "none"}
    />
  </div>
```

If we move the scrolling logic into `Logger.tsx`, we can remove `logs` from `SidePanel`'s `useLoggerStore` dependency. Thus, `SidePanel` will not re-render every time a log is received! This is a massive performance boost because `SidePanel` contains lots of state, canvas rendering logic, feedback state, and inputs. Re-rendering it every millisecond when streaming logs arrive is very expensive.
