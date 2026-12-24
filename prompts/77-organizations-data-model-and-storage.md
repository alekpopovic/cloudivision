# 77. Organizations Data Model and Storage

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **77**.

```text
Continue working on the cloudivision project.

Task:
Implement the organization data model.

Goal:
Prepare cloudivision for real multi-user and multi-team usage.

Data model:
- Organization
- OrganizationSettings
- OrganizationInvite optional
- OrganizationStatus optional

Storage:
Use the existing PostgreSQL storage if available for product/account data.
If the project direction is CRD-first, document the tradeoff and implement the chosen model consistently.

Organization fields:
- id
- name
- slug
- displayName
- description
- createdAt
- updatedAt
- status
- defaultProjectRole
- settings JSON

Rules:
- slug must be unique
- organization cannot be deleted if it has active projects unless forced
- audit event must be recorded on create/update/delete
- no secret values in organization settings

API:
- GET /api/v1/organizations
- POST /api/v1/organizations
- GET /api/v1/organizations/{id}
- PATCH /api/v1/organizations/{id}
- DELETE /api/v1/organizations/{id}

Angular UI:
- organization list
- organization detail
- create organization form
- organization switcher placeholder

Tests:
- create organization
- duplicate slug rejected
- update organization
- delete organization with projects blocked
- audit event recorded

Docs:
- docs/concepts/organizations.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Organization model exists.
- API endpoints work.
- Angular UI can list and create organizations.
- Existing dev/single-user mode remains usable.
```
