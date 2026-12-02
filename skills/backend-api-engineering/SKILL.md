---
name: backend-api-engineering
description: Use when building backend services, REST APIs, authentication flows, business logic, integrations, databases or server-side features.
---
# Backend and API engineering

## Workflow
1. Inspect framework, runtime, dependency versions, database and deployment environment.
2. Define resources, operations, schemas, status codes, pagination, filtering and error format.
3. Validate all untrusted input on the server; enforce authorization for every protected resource.
4. Keep business rules server-side; never trust client totals, roles, prices or ownership claims.
5. Use parameterized queries/ORM safely, transactions for multi-step changes and migrations for schema evolution.
6. Apply rate limits, secure session/token handling, CORS narrowly, CSRF protection where relevant and safe file upload controls.
7. Add structured logs without secrets or sensitive payloads; expose health/readiness checks where appropriate.
8. Test success, invalid input, unauthorized access, conflicts, failure and boundary cases.

## Deliverables
API contract, route/controller/service/data-layer plan, schema/migrations, error model, security notes, tests and setup instructions.
