# Claude project guidance

Read `AGENTS.md` first; it contains the shared standards for this repository. Then select and read only the relevant `skills/<name>/SKILL.md` for the current task. Do not load every skill when one or two are sufficient.

Inspect the repository before editing. Explain the plan for multi-file or architectural changes. Preserve user work, use small changes, and report precisely what was and was not verified. Follow the selected skill's trigger, workflow, output contract and quality gates. Never claim a command ran unless you ran it.

Claude-specific note: when using Claude Code or another Claude workflow that supports skill discovery, follow that product's current documented skill packaging and installation conventions. This repository's portable `skills/*/SKILL.md` files are source material; GitHub authorization by itself does not install them into Claude.
