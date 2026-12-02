---
name: automated-security-testing
description: Use for authorized defensive security testing pipelines, SAST, dependency scanning, secret scanning, DAST in staging, container and IaC checks, and CI security gates.
---
# Automated security testing
## Authorization and safety
Only scan repositories, applications and environments the user owns or is explicitly authorized to test. Prefer local/staging targets. Avoid destructive tests and production load.
## Workflow
1. Define scope, assets, environment, permissions, exclusions and safe rate limits.
2. Select proportionate tools: SAST, dependency/SBOM, secret scanning, IaC/container scanning and DAST for authorized staging.
3. Pin tool versions and configure rules with documented rationale; avoid broad ignore lists.
4. Protect scan credentials and redact secrets from logs/artifacts.
5. Triage findings for reachability, exploitability, false positives and business impact.
6. Add reproducible evidence and remediation guidance; verify fixes with reruns.
7. Integrate CI gates proportionate to severity and repository maturity.
8. Report coverage, tool versions, timestamps, exclusions and failed/unavailable checks.
## Quality gate
A scanner's silence is not proof of security. Never claim a scan ran or a vulnerability was confirmed without actual output.
