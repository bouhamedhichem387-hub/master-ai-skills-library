# Skill authoring guide

Every skill folder contains a `SKILL.md` with YAML frontmatter:

```yaml
---
name: short-kebab-case-name
description: Clear task trigger, scope, and when the skill should be used.
---
```

A good skill includes: purpose; activation triggers and non-triggers; required context; inspection steps; ordered workflow; decision rules; expected artifacts; quality checklist; safety boundaries; failure handling; and evaluation prompts. Keep the skill focused. Link supporting templates instead of copying large duplicated material. Use actionable verbs, concrete acceptance criteria and examples. Do not promise impossible quality or automatic tool access. Check product-specific packaging against current official docs before claiming auto-discovery.
