---
name: frontend-engineering
description: Use when implementing or refactoring responsive web frontends with HTML, CSS, JavaScript, TypeScript, React, Next.js, Vue or similar frameworks.
---
# Frontend engineering

## Workflow
1. Inspect package scripts, framework/version, routing, component conventions, styles and tests.
2. Confirm page requirements, states, breakpoints, browser support and data/API contracts.
3. Build semantic, accessible page structure and a coherent component hierarchy.
4. Define design tokens and reusable primitives; avoid premature component abstraction.
5. Implement responsive layouts mobile-first where suitable; prevent overflow and layout shift.
6. Handle async data, validation, loading, empty, error, retry and success states.
7. Optimize images, fonts, bundles and rendering; avoid unnecessary client-side JavaScript.
8. Add tests for critical interactions and verify keyboard, focus, contrast and responsive behavior.

## Quality gate
No console errors known to the implementation; no dead links or inert controls; forms validate; UI states are complete; no secrets in client code; dependencies and versions are appropriate. Report unrun checks honestly.
