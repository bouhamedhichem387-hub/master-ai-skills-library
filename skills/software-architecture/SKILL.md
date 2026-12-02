---
name: software-architecture
description: Use when planning or reviewing application structure, modules, APIs, data flow, architecture patterns, scalability, maintainability or technical trade-offs.
---
# Software architecture

## Workflow
1. Inspect the current stack, repository structure, deployment target and constraints.
2. Describe the system boundary, actors, core use cases and quality attributes.
3. Identify modules, responsibilities, dependencies, data ownership and trust boundaries.
4. Choose an architecture proportional to the product: modular monolith by default unless independent scaling/ownership justifies services.
5. Define API contracts, data model, error strategy, authentication/authorization and configuration.
6. Document key decisions with context, options, trade-offs and consequences.
7. Plan migrations, observability, testing, deployment and rollback.

## Outputs
Architecture overview, component responsibilities, data-flow description, API boundaries, ERD/UML where useful, decision records, risks and implementation sequence.

## Quality gate
Low coupling, explicit ownership, secure defaults, testability, operability and no needless abstraction. Never recommend microservices just because they sound advanced.
