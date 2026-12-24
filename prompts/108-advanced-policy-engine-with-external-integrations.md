# 108. Advanced Policy Engine With External Integrations

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **108**.

```text
Continue working on the cloudivision project.

Task:
Extend policy engine to support external integrations.

Goal:
Prepare cloudivision for advanced policy use cases.

External policy options:
- OPA skeleton
- Kubernetes ValidatingAdmissionPolicy docs
- custom webhook policy provider
- enterprise policy provider skeleton

Policy evaluation:
- internal default policy remains available
- external policy can be configured per organization/project/environment
- external policy failure mode:
  - fail-closed for production
  - fail-open optional for dev with warning
- policy decision must be auditable

Policy inputs:
- BuildRun
- PipelineTemplate
- Repository
- Release
- Environment
- user principal
- supply-chain metadata
- provider health

API/UI:
- policy configuration page
- policy decision detail
- policy test endpoint

Tests:
- internal policy still works
- external policy unavailable fail-closed
- external policy unavailable fail-open in dev
- policy denial audited
- UI displays external policy decision

Docs:
- docs/security/external-policy.md
- docs/concepts/policy.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- External policy integration is optional.
- Default internal policy remains working.
```
