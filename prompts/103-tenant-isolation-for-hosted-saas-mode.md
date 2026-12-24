# 103. Tenant Isolation for Hosted SaaS Mode

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **103**.

```text
Continue working on the cloudivision project.

Task:
Design and implement foundations for tenant isolation.

Goal:
Prepare the product model for hosted SaaS mode without breaking self-hosted installs.

Tenant concepts:
- Tenant
- Organization
- Project
- User
- ServiceAccount/API token
- RunnerAgent
- ProviderConfig

Rules:
- every product resource belongs to tenant/organization
- API queries are tenant-scoped
- audit events include tenant
- no cross-tenant access
- background workers/controllers must include tenant context
- logs/artifacts must be tenant-scoped

Implementation:
1. Add tenant context abstraction.
2. Add tenant ID to database-backed product models if applicable.
3. Ensure API middleware resolves tenant from auth/org context.
4. Add tests for cross-tenant isolation.
5. Do not force tenant complexity into pure Kubernetes CRDs unnecessarily; document mapping.

Angular UI:
- tenant/org switcher alignment
- no cross-tenant data display

Tests:
- user from tenant A cannot access tenant B
- audit filtered by tenant
- provider config tenant-scoped
- BuildRun API tenant filter

Docs:
- docs/security/tenant-isolation.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Tenant isolation foundation exists.
- Self-hosted dev mode still works.
```
