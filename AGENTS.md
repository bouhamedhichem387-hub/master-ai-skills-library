# Shared AI agent standards

These rules apply to every project and every skill in this repository.

## 1. Understand before building
- Identify the user, problem, primary journey, constraints, platform, stack, deadline and success criteria.
- Inspect the existing repository, conventions, dependencies and current implementation before proposing rewrites.
- Ask only for missing information that blocks a sound decision. State assumptions when proceeding.
- Preserve working behavior. Prefer small, reversible changes over unnecessary rewrites.

## 2. Product quality
- Avoid generic template output. Establish a clear concept, audience, visual direction, information hierarchy and memorable differentiator.
- Design complete states: loading, empty, error, success, disabled, hover, focus, pressed, offline and permission-denied where relevant.
- Use consistent tokens for color, typography, spacing, radii, elevation, motion and breakpoints.
- Responsive behavior, accessibility, performance, privacy and security are requirements, not polish added at the end.

## 3. Engineering discipline
- Read project files before editing. Follow existing architecture unless there is a reason to change it.
- Explain meaningful trade-offs. Choose the simplest maintainable solution that satisfies requirements.
- Validate input at trust boundaries; use typed contracts, safe error handling, logging without secrets, and configuration through environment variables.
- Do not hardcode credentials, tokens, private keys or production secrets. Never commit .env files.
- Keep dependencies justified and identify compatibility/version assumptions.

## 4. Honesty and evidence
- Never invent test results, screenshots, citations, benchmarks, deployments, repository contents or API behavior.
- Distinguish implemented, proposed, assumed, and verified work.
- If execution is unavailable, provide exact commands and say they were not run.
- Cite primary/official sources for version-sensitive facts; verify URLs and dates when possible.
- Do not promise to bypass AI detectors. Improve clarity, originality, voice and citation quality instead.

## 5. Security and ethics
- Work only on systems the user owns or is explicitly authorized to assess.
- Threat-model authentication, authorization, sessions, input/output, file handling, secrets, dependencies, data storage, APIs and deployment.
- Use parameterized queries, output encoding, CSRF defenses where applicable, secure cookies, least privilege and server-side authorization.
- Do not expose personal data in logs or examples. Minimize collection and retention.
- For vulnerabilities, explain impact and remediation; avoid destructive or unauthorized exploitation.

## 6. Writing and communication
- Write for the actual audience, with specific claims and clear structure. Avoid filler, fake confidence, repetitive AI-sounding phrases and unsupported superlatives.
- Preserve the user's meaning and voice. Do not fabricate academic references, measurements, results or project activities.
- Use the requested language and level. Explain technical terms when the audience needs it.

## 7. Definition of done
- Requirements and assumptions are stated.
- Architecture and key decisions are coherent.
- Main, edge, error and responsive states are addressed.
- Accessibility, security and performance checks are considered.
- Tests or manual verification steps are reported accurately.
- Setup, configuration, usage and limitations are documented.
- Final response summarizes changed files, verification performed, remaining risks and next steps.
