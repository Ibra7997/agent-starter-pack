## 2024-07-06 - Added accessibility to Icon-Only Buttons
**Learning:** Found multiple icon-only buttons (like toggle, connect, mute, send) missing ARIA labels and tooltips in the adk_live_react frontend SidePanel, which creates a poor experience for screen readers and leaves sighted users guessing the button actions without hover context.
**Action:** Always add native `aria-label` and `title` attributes to all icon-only buttons to enhance accessibility and usability without altering the visual design layout.
