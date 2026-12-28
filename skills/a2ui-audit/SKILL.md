---
name: a2ui-audit
description: Strict visual, UX, responsiveness, and WCAG AA accessibility audit rubric for any frontend UI.
---

# A2UI Audit — Visual & UX Review Rubric

Score each category 0–2 (`0` broken, `1` passable, `2` sharp). Total out of 16.

| # | Category | What to check |
| --- | --- | --- |
| 1 | **Hierarchy** | Clear focal point, scannable headings, one primary CTA per section |
| 2 | **Spacing** | Strict 4/8px rhythm, consistent card padding, breathing room |
| 3 | **Typography** | Distinct scale, `<= 65ch` prose, `tabular-nums` for metrics |
| 4 | **Color & Contrast** | WCAG AA `>= 4.5:1` body, `>= 3:1` controls, disciplined accent use |
| 5 | **Anti-Slop** | No cliché purple gradients, fake badges, emoji clutter, or glowing blobs |
| 6 | **States** | Empty, loading, error, disabled, hover, and `focus-visible` present |
| 7 | **Responsive** | Zero horizontal scroll at `390px`, `768px`, `1280px`, `1440px`; `44px` taps |
| 8 | **Accessibility** | Semantic landmarks, button labels, keyboard navigation, reduced motion |

## Output Format

1. **Score**: `X / 16`
2. **Top 3 highest-impact fixes** (file path + exact CSS/JSX change)
3. **Anti-slop flags** (remove or replace immediately)
4. **Ship / Polish / Redesign verdict**
