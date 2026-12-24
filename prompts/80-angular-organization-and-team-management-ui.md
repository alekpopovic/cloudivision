# 80. Angular Organization and Team Management UI

**Recommended reasoning level:** `medium`

Copy this prompt into Codex when the tracker reaches prompt **80**.

```text
Continue working on the cloudivision project.

Task:
Build the Angular UI for organizations, teams and memberships.

Goal:
Make multi-user management usable from the web application.

Pages:
1. Organizations
- list organizations
- create organization
- switch active organization

2. Organization detail
- overview
- projects
- teams
- members
- audit summary

3. Teams
- list teams
- create team
- team detail
- team members
- team project access

4. Members
- list members
- invite/add member
- change role
- remove member

5. Access control
- project access page
- role assignment page

UX requirements:
- clear empty states
- clear permission-denied messages
- role badges
- confirmation dialogs for destructive actions
- audit hints for membership changes

Implementation:
- Angular services for organization/team APIs
- reactive forms
- route guards where useful
- Tailwind-based layout
- no heavy UI framework

Tests:
- organization list renders
- create organization form validates
- team list renders
- member role selector works
- access denied state renders

Acceptance criteria:
- npm run build passes.
- npm test passes if configured.
- Organization switcher exists.
- Team/member management pages exist.
- UI does not expose secret data.
```
