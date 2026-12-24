# 105. License and Edition Model

**Recommended reasoning level:** `medium`

Copy this prompt into Codex when the tracker reaches prompt **105**.

```text
Continue working on the cloudivision project.

Task:
Design license and edition model.

Goal:
Prepare cloudivision for community, enterprise and hosted editions.

Create docs:
- docs/product/editions.md
- docs/product/licensing.md

Potential editions:
1. Community
- core CI/CD
- Kubernetes Job runner
- basic GitHub webhook
- basic GitOps
- local users/dev mode
- limited providers

2. Enterprise
- OIDC/SSO
- organizations/teams
- advanced audit
- policy enforcement
- remote runners
- HA profiles
- enterprise providers
- support

3. Hosted
- SaaS control plane
- billing
- managed UI/API
- remote agents
- hosted audit/log/artifact options

Feature gates:
- Define feature gate names.
- Define default enabled/disabled state.
- Define how self-hosted installs configure gates.
- Define how hosted mode enforces gates.

Implementation skeleton:
- internal/license
- FeatureGate interface
- Edition enum
- Noop/community license provider

Rules:
- Do not break open-source/community install.
- Do not hide security-critical features behind unclear checks.
- Document exactly what is gated.

Acceptance criteria:
- edition docs exist.
- feature gate skeleton exists if practical.
- existing functionality remains enabled.
- go test ./... passes if code changes are made.
```
