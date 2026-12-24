# 92. Provider Configuration UI

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **92**.

```text
Continue working on the cloudivision project.

Task:
Build provider configuration UI.

Goal:
Users should configure Git, registry, GitOps, secret, notification and supply-chain providers from the UI.

Pages:
- Providers list
- Provider detail
- Provider health
- Provider configuration form
- Secret reference helper
- Test connection action

Provider types:
- Git
- Registry
- GitOps
- Secrets
- Build
- Notifications
- Supply Chain

UX:
- show provider capabilities
- show required fields
- show secretRef instead of secret value
- test connection button
- clear validation errors
- provider health badge
- experimental provider label

API:
Use existing provider endpoints or add:
- POST /api/v1/providers/{type}/{name}/test
- PATCH /api/v1/provider-configs/{id}

Tests:
- provider list renders
- config form validates
- secret values are not shown
- test connection success/failure display
- experimental badge renders

Acceptance criteria:
- npm run build passes.
- Provider configuration UI exists.
- Secret values are never displayed.
- Test connection UX is clear.
```
