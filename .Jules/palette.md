## 2024-06-25 - Mocking audio play in jsdom
**Learning:** When testing React components that play audio/video streams, jsdom lacks `HTMLMediaElement.prototype.play()` causing tests to fail with "Error: Not implemented: HTMLMediaElement.prototype.play".
**Action:** Mock it globally in `setupTests.ts` by setting `window.HTMLMediaElement.prototype.play = () => Promise.resolve();`
