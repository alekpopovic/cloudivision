# 102. Hosted Control Plane Architecture

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **102**.

```text
Continue working on the cloudivision project.

Task:
Design hosted control plane architecture.

Goal:
Prepare cloudivision for a future SaaS mode where the control plane is hosted and customer workloads run in customer clusters.

Create docs:
- docs/architecture/hosted-control-plane.md
- docs/security/hosted-control-plane.md

Architecture should cover:
1. Hosted components
- API
- web
- auth
- organization/billing DB
- audit
- provider registry
- runner orchestration

2. Customer cluster components
- remote runner agent
- optional controller
- namespace isolation
- secret access
- GitOps provider integration

3. Communication model
- outbound-only agent connection preferred
- short-lived tokens
- heartbeat
- job lease
- log streaming
- artifact upload

4. Tenant isolation
- organization isolation
- project isolation
- data isolation
- secret isolation
- audit isolation

5. Data residency and privacy
- what data is stored in hosted control plane
- what stays in customer cluster
- configurable log/artifact storage

6. Threat model
- compromised runner
- compromised tenant token
- cross-tenant data leakage
- malicious build
- secret exfiltration

Acceptance criteria:
- hosted control plane architecture docs exist.
- security model is explicit.
- current self-hosted mode remains primary.
- SaaS mode is clearly marked future/experimental.
```
