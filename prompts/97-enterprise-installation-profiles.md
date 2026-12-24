# 97. Enterprise Installation Profiles

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **97**.

```text
Continue working on the cloudivision project.

Task:
Add enterprise installation profiles.

Goal:
Make Helm installation easier for common deployment modes.

Profiles:
- dev
- small-team
- production
- enterprise
- airgapped skeleton

Helm values:
- values-dev.yaml
- values-small-team.yaml
- values-production.yaml
- values-enterprise.yaml
- values-airgapped.yaml

Profile differences:
dev:
- auth disabled
- minimal resources
- local-friendly config

small-team:
- OIDC optional
- PostgreSQL optional
- basic resources

production:
- auth required
- PostgreSQL required for audit
- NetworkPolicy enabled
- resource limits
- ingress TLS
- security-check compatible

enterprise:
- external PostgreSQL
- external secrets
- provider configs
- HA API/web
- PDBs
- observability enabled

airgapped:
- image registry override
- no external calls by default
- local chart/image docs

Docs:
- docs/operations/install-profiles.md

Tests:
- helm template with each profile
- security-check production profile
- security-check enterprise profile

Acceptance criteria:
- helm template passes for all profiles.
- production/enterprise profiles have safe defaults.
- docs explain when to use each profile.
```
