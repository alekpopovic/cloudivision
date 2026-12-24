# 79. Project Access Control Enforcement

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **79**.

```text
Continue working on the cloudivision project.

Task:
Enforce project-level access control across API, UI and controllers.

Goal:
Users should only access projects they are allowed to access.

Access rules:
- org-admin can access all projects in organization
- project-admin can configure assigned projects
- developer can trigger BuildRuns on assigned projects
- viewer can read assigned projects
- auditor can read audit/reporting data
- no cross-organization access

API enforcement:
Apply permission checks to:
- Projects
- Repositories
- PipelineTemplates
- BuildRuns
- Releases
- Environments
- Audit events
- Provider configuration
- Notification configuration

Important:
- Frontend hiding is not security.
- Backend must enforce all permissions.
- Audit denied actions where useful.

Angular UI:
- hide actions based on permissions
- show “access denied” pages
- show current role on project page
- show useful 403 messages

Tests:
- cross-org access denied
- viewer can list BuildRuns but cannot trigger
- developer can trigger BuildRun
- project-admin can edit Repository
- auditor can export audit
- denied actions return structured API errors

Docs:
- docs/security/auth-rbac.md
- docs/reference/api.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Backend permission checks exist.
- UI reflects permission state.
- Access denied errors are clear.
```
