#!/usr/bin/env python3
"""Validate basic structure and links for the repository's portable skill packages."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
errors = []
if not SKILLS:
    errors.append("No skills/*/SKILL.md files found")
for path in SKILLS:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        continue
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{path.relative_to(ROOT)}: malformed frontmatter")
        continue
    front = parts[1]
    name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", front)
    desc = re.search(r"(?m)^description:\s*(.+)$", front)
    if not name:
        errors.append(f"{path.relative_to(ROOT)}: missing/invalid name")
    elif name.group(1) != path.parent.name:
        errors.append(f"{path.relative_to(ROOT)}: name must match folder {path.parent.name}")
    if not desc:
        errors.append(f"{path.relative_to(ROOT)}: missing description")
    if len(text.strip()) < 300:
        errors.append(f"{path.relative_to(ROOT)}: skill content appears too short")
readme = ROOT / "README.md"
if readme.exists():
    for target in re.findall(r"\]\(([^)]+)\)", readme.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "#")):
            continue
        if not (ROOT / target).exists():
            errors.append(f"README.md: broken local link {target}")
if errors:
    print("\n".join(errors))
    raise SystemExit(1)
print(f"Validated {len(SKILLS)} skill packages and README local links.")
