# Platform setup guide

This repository is the source of truth for portable instructions. Connecting GitHub grants repository access; it does not automatically install every skill into an AI product. Follow the relevant path below and check each product's current documentation because import and discovery behavior can change.

## Claude.ai
- For Claude's Skills feature, package skill folders in a ZIP with each folder containing SKILL.md and supporting files.
- Run python scripts/export_claude_skills.py from the repository root. It creates dist/claude-skills.zip and a mirrored .claude/skills/ directory.
- In Claude, open Skills management and upload/enable the ZIP if the feature is available to your account. Follow the current UI and permission prompts.
- A GitHub connection alone does not upload or enable skills in Claude.ai.

## Claude Code
- Claude Code supports project guidance through CLAUDE.md and skill folders in its supported skills directory. This repository includes CLAUDE.md; run the export script to create .claude/skills/<skill-name>/SKILL.md from skills/.
- Open the repository as the working project and verify Claude Code discovers the skills. Claude.ai web Skills and Claude Code may use different setup flows.

## ChatGPT
- Use AGENTS.md as shared project instructions where your ChatGPT/Codex workflow supports it.
- For a custom GPT or Project, add relevant instruction files and upload only the skill files needed for the task as knowledge/context. For Codex, place AGENTS.md in the repository root.
- GitHub app authorization permits supported repository operations; it does not install every Markdown skill into all ChatGPT conversations automatically.

## Gemini
- Use GEMINI.md as project guidance in Gemini CLI or supported project workflows. Add only relevant skill files as context. Confirm current product support for repository-level instruction discovery.

## GitHub Copilot
- Repository-wide instructions live in .github/copilot-instructions.md. Supported IDEs may also support path-specific instruction files. Add focused rules as the project grows.
- Open the repository in a supported IDE with GitHub authorized and verify instructions are being applied.

## Cursor
- Rules are in .cursor/rules/*.mdc. Open this repository in Cursor and check the Rules panel for discovery. Use focused rules with activation descriptions; do not mark every specialist rule as always-on.

## Universal workflow
1. Clone/open the repository in the target assistant's supported environment.
2. Load shared standards (AGENTS.md) and select only the skill(s) matching the task.
3. Give the assistant the project brief and ask it to inspect the codebase before editing.
4. Ask for a plan for substantial changes; approve external/destructive actions.
5. Require real tests/build evidence and a summary of limitations.
6. Re-check current official documentation for fast-changing frameworks and tool-specific setup.

## Limitations
No repository can guarantee that an AI assistant will produce perfect output. Skills are structured operating instructions and quality gates; results still depend on model, context, tools, current documentation, user requirements and verification.
