# Master AI Skills Library

A practical, tool-aware collection of reusable AI workflows for building distinctive, polished, secure websites and applications, Android products, academic deliverables, diagrams, and professional technical documents.

**Principle:** ship thoughtful products, not generic templates. Every skill defines when to activate, what context to gather, the workflow, quality gates, and expected deliverables. Never claim code was run, tests passed, a site was deployed, or a citation was verified unless evidence exists.

## Quick start

1. Browse `skills/` and choose the folder matching the task.
2. Read its complete `SKILL.md`; follow its activation description and workflow.
3. Add the shared standards in `AGENTS.md` to the project context.
4. For Claude, use the relevant skill package in a Claude-supported skills workflow or attach its instructions to a Project. For Claude Code, place applicable project instructions in `CLAUDE.md` and use supported skill directories.
5. For ChatGPT, provide the relevant skill file as context or use it in a configured custom GPT/workflow. GitHub connection alone does not auto-install skills.
6. For Gemini, use `GEMINI.md` as project guidance and provide relevant skill files as context.
7. For GitHub Copilot, use `.github/copilot-instructions.md`; for Cursor, use `.cursor/rules/*.mdc`.

Tool support varies by product and version. These files are portable instruction packages, not a guarantee that every assistant automatically discovers every folder.

## Skills index

| Area | Skill |
|---|---|
| Product thinking & architecture | [Product discovery](skills/product-discovery/SKILL.md), [software architecture](skills/software-architecture/SKILL.md) |
| Premium web experiences | [Web experience design](skills/web-experience-design/SKILL.md), [frontend engineering](skills/frontend-engineering/SKILL.md), [backend & API](skills/backend-api-engineering/SKILL.md) |
| Android | [Android Studio & Kotlin](skills/android-kotlin/SKILL.md), [motion & interaction](skills/motion-interaction-design/SKILL.md) |
| Visual design | [UI/UX & design systems](skills/ui-ux-design-systems/SKILL.md), [content & UX writing](skills/ux-writing-content/SKILL.md) |
| Quality & protection | [Application security](skills/application-security/SKILL.md), [testing & quality](skills/testing-quality/SKILL.md), [accessibility & performance](skills/accessibility-performance/SKILL.md) |
| Academic & communication | [PFE & reports](skills/pfe-report-writing/SKILL.md), [UML & system modelling](skills/uml-system-modeling/SKILL.md), [technical documentation](skills/technical-documentation/SKILL.md) |
| Delivery | [DevOps & deployment](skills/devops-deployment/SKILL.md), [AI workflow engineering](skills/ai-workflow-engineering/SKILL.md) |

## Repository map

- `AGENTS.md`: shared engineering, honesty, security and delivery standards.
- `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/rules/`: tool/project guidance.
- `skills/<skill-name>/SKILL.md`: individual, triggerable skill packages with YAML frontmatter.
- `prompts/`: reusable task starters.
- `templates/`: report, product brief and review templates.
- `tests/skill-evaluations.md`: prompts and expected behavior for evaluating skills.
- `archive/`: original catalogue retained for reference.

## Quality bar

A skill is not complete because it names a technology. It must specify triggers, inputs to inspect, a safe step-by-step method, concrete outputs, quality checks, failure handling, and at least one evaluation prompt. See [skill authoring guide](docs/SKILL_AUTHORING.md).

## Contributing

Keep skills focused, evidence-based, stack-aware and vendor-neutral where possible. Prefer official documentation for fast-changing APIs. Never add secrets, credentials, private user data, or unsafe exploit instructions. Add evaluation prompts for behavior changes. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. See [LICENSE](LICENSE). Third-party trademarks and product names belong to their respective owners.
