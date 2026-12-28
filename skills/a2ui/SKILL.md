---
name: a2ui
description: Opinionated UI design skill for Antigravity, Claude Code, Codex, and Cursor. Kills generic AI slop and ships crisp, high-contrast, accessible, product-grade interfaces.
---

# A2UI — Production UI Design Skill

Use this skill whenever creating, redesigning, polishing, or reviewing a web app, landing page, dashboard, mobile UI, or component library.

## 1. Commit to a Direction Before Writing Code

Before editing any UI file, decide and state in 3 short lines:
1. **Tone**: pick one concrete aesthetic (e.g., *technical Swiss grid*, *warm editorial*, *high-density developer console*, *calm minimalist product*). Never mix generic glassmorphism + purple gradients + glowing cards.
2. **Surface & Accent**: choose 1 neutral surface ramp + 1 primary accent + semantic status colors (`success`, `warning`, `danger`).
3. **Typography Pair**: pick 1 expressive display/UI face and 1 monospace face for data/code/numbers. Apply `tabular-nums` to all metrics, prices, tables, and timers.

## 2. Hard Anti-Slop Rules

Reject and replace these default LLM tells immediately:
- Purple/indigo-to-pink hero gradients and glowing blurred orbs
- Default `Inter` everywhere with zero hierarchy or letter-spacing control
- Uniform 3-card feature grids with identical emoji icons
- Gradient text on every heading
- Decorative "New ✨" badges, pulsing dots, or fake live indicators
- Centered walls of text wider than `65ch`
- Low-contrast muted gray body text on dark or tinted surfaces
- Uneven padding (`p-5` next to `p-7` with arbitrary gaps)

## 3. Spacing, Grid & Visual Hierarchy

- Use a strict **4px / 8px spatial scale** (`4, 8, 12, 16, 24, 32, 48, 64, 96`).
- Group related controls closer together than unrelated groups (**law of proximity**).
- Align everything to an explicit column grid; max content width `1200–1280px` for marketing, full fluid width with max-width reading zones for dashboards.
- Keep one dominant focal point per viewport (`<h1>` or primary data metric or hero visual).
- Use `border` hairlines (`1px solid var(--border)`) or subtle surface elevation shifts instead of heavy drop shadows.

## 4. Typography & Readability

- Body size: `15–16px` (`0.9375–1rem`) with `1.5–1.6` line-height.
- Headings: tight tracking (`-0.02em` to `-0.04em`), tighter line-height (`1.05–1.2`).
- Minimum readable micro-label: `12px` (`0.75rem`) with strong contrast.
- Never place more than 1 uppercase tracked eyebrow per section.

## 5. Color & Contrast (WCAG AA Minimum)

- Body text contrast: **>= 4.5:1** against its background.
- Large text (>= 18pt / 24px or 14pt bold) & UI controls: **>= 3:1**.
- Never rely on color alone for state—pair with icon, label, or border treatment.
- Support both dark and light tokens using CSS custom properties (`--bg`, `--surface`, `--surface-elevated`, `--border`, `--text`, `--text-muted`, `--accent`, `--accent-fg`).

## 6. Motion & Micro-Interactions

- Animate only `transform` and `opacity` (GPU-composited, 60fps).
- Default durations: `120–180ms` for hover/press, `220–320ms` for drawers/modals.
- Always honor `@media (prefers-reduced-motion: reduce)`.
- Provide instant feedback for every interactive state: `default`, `hover`, `active`, `focus-visible`, `disabled`, `loading`, `empty`, and `error`.

## 7. Real States & Edge Cases

Before finishing any UI component, verify:
- **Empty state** with clear next action
- **Loading state** using matching skeleton geometry (no spinner soup)
- **Error state** with human-readable message + retry button
- **Long text / overflow** (`truncate`, `min-w-0`, wrapping)
- **Mobile viewport** (`390px` width — no horizontal scroll, `44x44px` min tap targets)
- **Keyboard navigation** (`Tab`, `Enter`, `Escape`, visible `:focus-visible` ring)

## 8. Final Ship Checklist

1. Does it look intentional if you remove all logos and shadows?
2. Are spacing, radii, and border weights consistent across the entire screen?
3. Are all real interactive states implemented and accessible?
4. Zero console errors, zero horizontal overflow at `390px`, `768px`, and `1440px`?
