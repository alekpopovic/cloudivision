# 78. Teams, Memberships and Role Mapping

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **78**.

```text
Continue working on the cloudivision project.

Task:
Implement teams, memberships and role mapping.

Goal:
Allow organizations to manage access through users, teams and roles.

Models:
- Team
- Membership
- TeamMembership
- RoleBinding or AccessGrant

Roles:
- org-admin
- project-admin
- developer
- viewer
- auditor

Membership fields:
- userId or subject
- organizationId
- role
- status
- createdAt
- updatedAt

Team fields:
- id
- organizationId
- slug
- displayName
- description
- createdAt
- updatedAt

Rules:
- org-admin can manage teams and memberships
- project-admin can manage project-level access
- developer can trigger builds
- viewer can read
- auditor can read audit/reports only
- membership changes must create audit events

API:
- GET /api/v1/organizations/{orgId}/teams
- POST /api/v1/organizations/{orgId}/teams
- GET /api/v1/organizations/{orgId}/members
- POST /api/v1/organizations/{orgId}/members
- PATCH /api/v1/organizations/{orgId}/members/{memberId}
- DELETE /api/v1/organizations/{orgId}/members/{memberId}
- POST /api/v1/teams/{teamId}/members
- DELETE /api/v1/teams/{teamId}/members/{memberId}

Angular UI:
- team list
- team detail
- member list
- add member form
- role selector

Tests:
- org-admin can manage members
- developer cannot manage members
- viewer cannot trigger build
- auditor cannot trigger build
- team membership grants access
- audit event recorded

Docs:
- docs/security/auth-rbac.md
- docs/concepts/teams.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Teams and memberships exist.
- Roles are enforced by backend.
- UI shows teams and members.
```
