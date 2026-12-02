---
name: application-security
description: Use when reviewing, designing or hardening a website, API, Android app, authentication system, database or deployment for security and privacy.
---
# Application security

## Boundaries
Assess only systems and accounts the user owns or is authorized to test. Prefer defensive review, safe test environments and non-destructive validation.

## Workflow
1. Map assets, data sensitivity, entry points, trust boundaries, roles and threat actors.
2. Review authentication, authorization, session lifecycle, password reset, MFA and account recovery.
3. Check injection risks, output encoding, XSS, CSRF, SSRF, IDOR/BOLA, file upload, deserialization and unsafe redirects as applicable.
4. Check secrets, environment configuration, TLS, security headers, CORS, cookies, rate limits and dependency vulnerabilities.
5. Verify server-side ownership and role checks; use least privilege and deny-by-default.
6. Review logging, backups, retention, data minimization and privacy disclosures.
7. Prioritize findings by exploitability, impact and exposure; provide safe reproduction steps and concrete fixes.
8. Recommend tests and re-check remediations without claiming scans were run if unavailable.

## Output
Executive summary, scope/authorization, findings with severity and evidence, impact, remediation, verification steps and residual risk. Never include live secrets or destructive payloads.
