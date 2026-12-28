# A2UI Skills

[![CI](https://github.com/ayushrajdev9-dev/a2ui-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/ayushrajdev9-dev/a2ui-skills/actions/workflows/ci.yml)
[![Antigravity](https://img.shields.io/badge/Antigravity-compatible-0ea5e9.svg)](#install)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-compatible-d97706.svg)](#install)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **Made by [Ayush Rajdev](https://github.com/ayushrajdev9-dev)** · Founder @ A2cloud

**Stop AI coding agents from generating purple-gradient, generic "AI slop" UI.**

**A2UI Skills** is an open-source, zero-dependency UI design skill pack for **Antigravity**, **Claude Code**, **Codex**, and **Cursor**. One install forces your agent to commit to an intentional aesthetic, use strict 4/8px spacing, hit WCAG AA contrast, implement every empty/loading/error state, and audit its own output before shipping.

## Included Skills

| Skill | Purpose |
| --- | --- |
| **`a2ui`** | Full production UI design rules (hierarchy, anti-slop ban list, typography, color, motion, edge cases) |
| **`a2ui-audit`** | 16-point visual, responsive, and WCAG AA accessibility audit rubric |
| **`a2ui-tokens`** | Dark/light semantic CSS custom properties + reduced-motion starter |

## Install

```bash
git clone https://github.com/ayushrajdev9-dev/a2ui-skills.git
cd a2ui-skills

# Antigravity (~/.gemini/skills)
python3 install.py --target antigravity

# Claude Code (~/.claude/skills)
python3 install.py --target claude

# Shared agents dir (~/.agents/skills)
python3 install.py --target agents

# Current repo only (./.agents/skills)
python3 install.py --target local
```

## Works With

- **Google Antigravity** (`~/.gemini/skills/`)
- **Claude Code** (`~/.claude/skills/`)
- **OpenAI Codex CLI / OpenCode / Cursor** (`~/.agents/skills/` or `./.agents/skills/`)

## Why A2UI Exists

Out-of-the-box LLMs converge on the same clichés: Inter font everywhere, purple-pink gradients, glowing blobs, identical 3-card emoji grids, and missing error/empty states. A2UI gives every AI agent a sharp, testable design contract.

## License

MIT © [Ayush Rajdev](https://github.com/ayushrajdev9-dev)
