## 2026-06-24 - Missing ARIA Labels on Icon-Only Buttons
**Learning:** Found a pattern where icon-only buttons (like toggle side panel, connect, mute, etc.) lack `aria-label` attributes and `title` tooltips, causing accessibility issues for screen readers and missing context for mouse users.
**Action:** Added `aria-label` and `title` to icon-only buttons in SidePanel, and updated shared `MediaStreamButton` component to enforce providing these labels via props (`onLabel`/`offLabel`).
