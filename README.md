# Master AI Skills Library

A practical, tool-aware collection of reusable AI workflows for building distinctive, polished, secure websites and applications, Android products, academic deliverables, diagrams and professional technical documents.

**Principle:** ship thoughtful products, not generic templates. Each skill defines when to activate, what context to gather, the workflow, quality gates and expected deliverables. Never claim code was run, tests passed, a site was deployed or a citation was verified unless evidence exists.

## Quick start
1. Browse `skills/` and choose the folder matching the task.
2. Read its complete `SKILL.md`; follow its activation description and workflow.
3. Add shared standards from `AGENTS.md` to the project context.
4. Claude: use skill packages in a Claude-supported skills workflow or attach instructions to a Project. Claude Code can use project guidance in `CLAUDE.md` and supported skill directories.
5. ChatGPT: provide the relevant skill as context or use it in a configured GPT/workflow. GitHub connection alone does not auto-install skills.
6. Gemini: use `GEMINI.md` as project guidance and provide relevant skill files.
7. Copilot: use `.github/copilot-instructions.md`; Cursor: use `.cursor/rules/*.mdc`.

Tool support varies by product and version. These are portable instruction packages, not a guarantee every assistant auto-discovers every folder.

## Skills index

### Product and architecture
- [Product discovery](skills/product-discovery/SKILL.md)
- [Software architecture](skills/software-architecture/SKILL.md)
- [Full-stack product engineering](skills/full-stack-product-engineering/SKILL.md)

### Web design and engineering
- [Distinctive web experience design](skills/web-experience-design/SKILL.md)
- [Frontend engineering](skills/frontend-engineering/SKILL.md)
- [Backend and API engineering](skills/backend-api-engineering/SKILL.md)
- [SEO and web content](skills/seo-web-content/SKILL.md)
- [Brand identity and art direction](skills/brand-identity-art-direction/SKILL.md)
- [UI/UX and design systems](skills/ui-ux-design-systems/SKILL.md)
- [UX writing and content](skills/ux-writing-content/SKILL.md)

### Android and motion
- [Android Studio and Kotlin](skills/android-kotlin/SKILL.md)
- [Android visual product design](skills/android-visual-product-design/SKILL.md)
- [Motion and interaction design](skills/motion-interaction-design/SKILL.md)

### Engineering quality and security
- [Database engineering](skills/database-engineering/SKILL.md)
- [Application security](skills/application-security/SKILL.md)
- [Testing and quality](skills/testing-quality/SKILL.md)
- [Accessibility and performance](skills/accessibility-performance/SKILL.md)
- [DevOps and deployment](skills/devops-deployment/SKILL.md)

### Academic and communication
- [PFE and academic report writing](skills/pfe-report-writing/SKILL.md)
- [UML and system modelling](skills/uml-system-modeling/SKILL.md)
- [Technical documentation](skills/technical-documentation/SKILL.md)
- [AI workflow engineering](skills/ai-workflow-engineering/SKILL.md)

## Repository map
- `AGENTS.md`: shared engineering, honesty, security and delivery standards.
- `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/rules/`: tool/project guidance.
- `skills/<skill-name>/SKILL.md`: individual skill packages with YAML frontmatter.
- `prompts/`: reusable task starters.
- `templates/`: report and product brief templates.
- `tests/skill-evaluations.md`: evaluation prompts and expected behavior.
- `docs/`: skill authoring guide.
- `archive/`: original catalogue retained for reference.

## Quality bar
A skill is not complete because it names a technology. It must specify triggers, inputs to inspect, a safe workflow, concrete outputs, quality checks, failure handling and evaluation prompts. See [skill authoring guide](docs/SKILL_AUTHORING.md).

## Contributing
Keep skills focused, evidence-based, stack-aware and vendor-neutral where possible. Prefer official documentation for fast-changing APIs. Never add secrets, credentials or private user data. Add evaluation prompts for behavior changes. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
MIT. See [LICENSE](LICENSE). Third-party trademarks and product names belong to their respective owners.
