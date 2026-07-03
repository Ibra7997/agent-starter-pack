## 2024-07-24 - Interactive Element Tooltips
**Learning:** Found that many interactive icon-only buttons lacked aria-labels or title tooltips, which could hinder screen reader users and those looking for more context on hover.
**Action:** Always verify that interactive components (especially custom ones like MediaStreamButton) accept and correctly render accessibility properties like `aria-label` and `title`.
