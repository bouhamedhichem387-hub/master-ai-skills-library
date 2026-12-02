#!/usr/bin/env python3
"""Export portable skills into Claude Code layout and a ZIP for supported Claude Skills upload.

Run from repository root:
    python scripts/export_claude_skills.py

This script packages local Markdown skill files only. It does not authenticate to Claude,
upload files, enable a skill, or change any Claude account settings.
"""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
CLAUDE_ROOT = ROOT / ".claude" / "skills"
DIST = ROOT / "dist"
ZIP_PATH = DIST / "claude-skills.zip"

def main() -> None:
    if not SKILLS.is_dir():
        raise SystemExit("skills/ directory not found")
    skill_files = sorted(SKILLS.glob("*/SKILL.md"))
    if not skill_files:
        raise SystemExit("No skills/*/SKILL.md files found")
    DIST.mkdir(exist_ok=True)
    with ZipFile(ZIP_PATH, "w", ZIP_DEFLATED) as archive:
        for source in skill_files:
            skill_name = source.parent.name
            archive.write(source, (Path(skill_name) / "SKILL.md").as_posix())
            target = CLAUDE_ROOT / skill_name / "SKILL.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"Packaged {len(skill_files)} skills into {ZIP_PATH.relative_to(ROOT)}")
    print(f"Mirrored Claude Code skills into {CLAUDE_ROOT.relative_to(ROOT)}")
    print("Upload/enable the ZIP manually in Claude if your account supports Skills.")

if __name__ == "__main__":
    main()
