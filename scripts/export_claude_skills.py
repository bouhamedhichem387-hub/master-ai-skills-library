#!/usr/bin/env python3
"""Export the repository skills for Claude Code and build a Claude plugin ZIP.

Run from the repository root:
    python scripts/export_claude_skills.py

This creates:
- .claude/skills/<name>/SKILL.md for Claude Code
- dist/claude-skills.zip for supported individual Skills import flows
- dist/master-ai-skills-plugin.zip for Claude's plugin uploader
It does not upload or enable anything in a Claude account.
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
CLAUDE_ROOT = ROOT / ".claude" / "skills"
DIST = ROOT / "dist"
SKILLS_ZIP = DIST / "claude-skills.zip"
PLUGIN_DIR = DIST / "master-ai-skills-plugin"
PLUGIN_ZIP = DIST / "master-ai-skills-plugin.zip"


def validate_skill(path: Path) -> tuple[str, str]:
    content = path.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    parts = content.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"{path}: malformed YAML frontmatter")
    frontmatter = parts[1]
    name_match = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", frontmatter)
    desc_match = re.search(r"(?m)^description:\s*(.+)$", frontmatter)
    if not name_match or not desc_match:
        raise ValueError(f"{path}: frontmatter needs valid name and description")
    name = name_match.group(1)
    description = desc_match.group(1).strip().strip('"').strip("'")
    if name != path.parent.name:
        raise ValueError(f"{path}: skill name must match folder {path.parent.name}")
    if not description:
        raise ValueError(f"{path}: description is empty")
    return name, description


def main() -> None:
    if not SKILLS.is_dir():
        raise SystemExit("skills/ directory not found")
    skill_files = sorted(SKILLS.glob("*/SKILL.md"))
    if not skill_files:
        raise SystemExit("No skills/*/SKILL.md files found")

    validated: list[tuple[Path, str, str]] = []
    names: set[str] = set()
    for source in skill_files:
        name, description = validate_skill(source)
        if name in names:
            raise SystemExit(f"Duplicate skill name: {name}")
        names.add(name)
        validated.append((source, name, description))

    DIST.mkdir(exist_ok=True)
    with ZipFile(SKILLS_ZIP, "w", ZIP_DEFLATED) as archive:
        for source, name, _ in validated:
            archive.write(source, (Path(name) / "SKILL.md").as_posix())
            target = CLAUDE_ROOT / name / "SKILL.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")

    if PLUGIN_DIR.exists():
        shutil.rmtree(PLUGIN_DIR)
    plugin_skills = PLUGIN_DIR / "skills"
    plugin_skills.mkdir(parents=True)
    manifest_dir = PLUGIN_DIR / ".claude-plugin"
    manifest_dir.mkdir()
    manifest = {
        "name": "master-ai-skills-library",
        "displayName": "Master AI Skills Library",
        "version": "1.0.0",
        "description": "A curated collection of practical skills for software engineering, UI/UX, security, Android, 3D, presentations and professional documents.",
        "author": {"name": "Master AI Skills Library"},
        "repository": "https://github.com/bouhamedhichem387-hub/master-ai-skills-library",
        "license": "MIT",
        "keywords": ["software-engineering", "ui-ux", "security", "android", "3d", "presentations", "documentation"],
    }
    (manifest_dir / "plugin.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    for source, name, _ in validated:
        target = plugin_skills / name / "SKILL.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)

    plugin_readme = """# Master AI Skills Library — Claude Plugin

This plugin bundles the specialist skills from the public repository:
https://github.com/bouhamedhichem387-hub/master-ai-skills-library

The skills provide reusable workflows and quality checks. They do not guarantee perfect output; verify generated code, documents, designs and tests.

To update, download a fresh plugin ZIP from the repository's GitHub Actions artifacts and use Claude's plugin upload/update flow.
"""
    (PLUGIN_DIR / "README.md").write_text(plugin_readme, encoding="utf-8")
    with ZipFile(PLUGIN_ZIP, "w", ZIP_DEFLATED) as archive:
        for file_path in sorted(PLUGIN_DIR.rglob("*")):
            if file_path.is_file():
                archive.write(file_path, file_path.relative_to(PLUGIN_DIR).as_posix())

    print(f"Validated and packaged {len(validated)} unique skills.")
    print(f"Claude Skills ZIP: {SKILLS_ZIP.relative_to(ROOT)}")
    print(f"Claude plugin ZIP: {PLUGIN_ZIP.relative_to(ROOT)}")
    print(f"Claude Code skills: {CLAUDE_ROOT.relative_to(ROOT)}")
    print("No Claude account was accessed or modified; upload and enable manually.")


if __name__ == "__main__":
    main()
