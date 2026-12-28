#!/usr/bin/env python3
"""Zero-dependency installer for A2UI skills (Antigravity, Claude Code, Codex, Cursor)."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path
from typing import Dict, List

SKILLS_SRC = Path(__file__).resolve().parent / "skills"

TARGET_DIRS: Dict[str, Path] = {
    "antigravity": Path.home() / ".gemini" / "skills",
    "claude": Path.home() / ".claude" / "skills",
    "agents": Path.home() / ".agents" / "skills",
    "local": Path.cwd() / ".agents" / "skills",
}


def available_skills() -> List[Path]:
    return sorted(p for p in SKILLS_SRC.iterdir() if p.is_dir() and (p / "SKILL.md").exists())


def install_skills(target_dir: Path, skill_names: List[str] | None = None, dry_run: bool = False) -> List[Path]:
    installed: List[Path] = []
    for skill_dir in available_skills():
        if skill_names and skill_dir.name not in skill_names:
            continue
        dest = target_dir / skill_dir.name
        if not dry_run:
            target_dir.mkdir(parents=True, exist_ok=True)
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(skill_dir, dest)
        installed.append(dest)
    return installed


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="a2ui-install",
        description="Install A2UI UI design skills into Antigravity, Claude Code, or .agents/skills.",
    )
    parser.add_argument(
        "--target",
        choices=list(TARGET_DIRS.keys()),
        default="antigravity",
        help="Destination agent skill directory",
    )
    parser.add_argument("--dest", type=Path, help="Custom destination directory")
    parser.add_argument("--skill", action="append", help="Install specific skill(s) only")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be installed")
    args = parser.parse_args()

    target_dir = args.dest if args.dest else TARGET_DIRS[args.target]
    installed = install_skills(target_dir, skill_names=args.skill, dry_run=args.dry_run)
    prefix = "[dry-run] " if args.dry_run else ""
    for path in installed:
        print(f"{prefix}installed: {path}")
    if not installed:
        print("No matching skills found.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
