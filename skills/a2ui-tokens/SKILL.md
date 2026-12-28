---
name: a2ui-tokens
description: Generates clean CSS custom properties and Tailwind design tokens for consistent dark and light themes.
---

# A2UI Tokens — Design System Starter

When starting a new project without a design system, emit semantic tokens first (never raw hex scatter).

```css
:root {
  --bg: #0b0d10;
  --surface: #11151a;
  --surface-elevated: #171c23;
  --border: #242b35;
  --text: #eef2f6;
  --text-muted: #98a4b3;
  --accent: #38bdf8;
  --accent-fg: #06131c;
  --success: #22c55e;
  --warning: #f59e0b;
  --danger: #ef4444;
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
}

@media (prefers-color-scheme: light) {
  :root {
    --bg: #f8fafc;
    --surface: #ffffff;
    --surface-elevated: #f1f5f9;
    --border: #dbe2ea;
    --text: #0f172a;
    --text-muted: #475569;
    --accent: #0284c7;
    --accent-fg: #ffffff;
  }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```
