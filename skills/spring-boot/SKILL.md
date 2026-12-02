---
name: spring-boot
description: Use for Java/Kotlin Spring Boot backend services, REST APIs, Spring Security, JPA/Hibernate, validation, transactions, testing and production configuration.
---
# Spring Boot engineering
1. Inspect Java/Kotlin, Spring Boot, Gradle/Maven, dependency versions, profiles, package structure and existing conventions.
2. Define controller/service/domain/repository boundaries; keep business rules out of controllers.
3. Use DTOs and explicit mapping; do not expose persistence entities directly as public API contracts.
4. Validate request data, return consistent error responses and enforce authorization in service/security layers.
5. Configure Spring Security with least privilege, secure password hashing, session/token strategy, CSRF decisions and safe CORS.
6. Use JPA carefully: transaction boundaries, fetch strategy, N+1 detection, constraints, pagination and migrations.
7. Keep secrets in environment/secret stores; separate profiles and avoid production defaults in source.
8. Test service logic, repository behavior, API contracts, validation and authorization failures.
## Deliver
Package structure, endpoint contracts, DTOs, security configuration, entity relationships, migrations, tests and run instructions.
## Quality gate
No mass assignment, insecure ID access, exposed entities/secrets, unbounded queries or false test claims.
