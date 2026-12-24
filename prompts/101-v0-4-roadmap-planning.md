# 101. v0.4 Roadmap Planning

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **101**.

```text
Continue working on the cloudivision project.

Task:
Create the v0.4 roadmap.

Goal:
Define the next product increment after v0.3.

Create:
- docs/roadmap/v0.4.md
- docs/roadmap/v0.4-backlog.md

Suggested v0.4 focus:
1. Hosted control plane architecture
- SaaS control plane
- customer clusters
- remote agents
- tenant isolation

2. Billing and plan limits
- organizations
- plans
- usage metering
- build minutes
- runner concurrency
- retention limits

3. License and editions
- community edition
- enterprise edition
- hosted edition
- feature gates

4. Advanced multi-cluster
- cluster targets
- runner pools across clusters
- deployment targets
- cluster health

5. Enterprise security
- SSO/OIDC hardening
- SCIM planning
- audit exports
- policy integrations
- external secrets

6. Public productization
- documentation site
- example library
- release artifacts
- install profiles
- support matrix

For each roadmap item include:
- problem
- user value
- proposed solution
- acceptance criteria
- risks
- dependencies
- must-have/nice-to-have classification

Acceptance criteria:
- docs/roadmap/v0.4.md exists.
- docs/roadmap/v0.4-backlog.md exists.
- Roadmap is realistic.
- v0.4 builds on v0.3 results.
```
