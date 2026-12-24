# 98. High Availability and Controller Scaling

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **98**.

```text
Continue working on the cloudivision project.

Task:
Harden cloudivision for high availability.

Goal:
Allow production installs to run reliably with multiple replicas where appropriate.

Components:
- API
- web
- controller
- runner Jobs
- PostgreSQL external dependency

Requirements:
1. API
- multiple replicas supported
- stateless where possible
- readiness/liveness probes
- PDB optional
- HPA optional

2. Web
- multiple replicas supported
- static serving
- readiness/liveness probes
- PDB optional

3. Controller
- leader election enabled for multiple replicas
- metrics still works
- no duplicate reconcile side effects

4. Runner
- runner Jobs unaffected by API scaling
- concurrency controlled by RunnerPool

5. Database
- document external HA PostgreSQL recommendation
- connection pool config

Helm:
- replicaCount settings
- PDB
- HPA optional
- leader election settings
- topology spread constraints

Tests:
- helm template HA values
- controller leader election config present
- API/web multiple replicas render

Docs:
- docs/operations/high-availability.md

Acceptance criteria:
- go test ./... passes.
- helm template passes.
- HA docs exist.
- controller supports leader election.
```
