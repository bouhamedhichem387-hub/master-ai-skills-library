---
name: testing-quality
description: Use for unit, integration, API, UI, end-to-end, regression, accessibility and performance testing.
---
# Testing and quality engineering
1. Inspect critical journeys, risks, architecture and current test tooling.
2. Choose test levels deliberately: unit for logic, integration for boundaries, end-to-end for essential journeys.
3. Define expected behavior and edge cases before writing tests.
4. Cover valid/invalid input, boundaries, permissions, network failure and regressions.
5. Keep tests deterministic; isolate external services and control time/randomness.
6. Add accessibility/responsive checks for UI and security checks for trust boundaries.
7. Run only available commands; capture actual output and diagnose failures.
8. Report passed, failed, skipped and not-run checks separately.
## Quality gate
Tests assert meaningful behavior. Include reproducible commands and coverage gaps. Never report false green results.
