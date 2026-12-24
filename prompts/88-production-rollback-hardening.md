# 88. Production Rollback Hardening

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **88**.

```text
Continue working on the cloudivision project.

Task:
Harden production rollback behavior.

Goal:
Rollback should be safe, auditable and policy-controlled.

Rules:
1. Rollback creates a new Release.
2. Old Release is immutable.
3. Rollback target must be a previously successful Release.
4. Rollback uses image digest, not only tag.
5. Production rollback requires approval unless emergency mode is enabled.
6. Policy can block rollback if image violates current rules.
7. Audit event is recorded.

API:
- POST /api/v1/releases/{namespace}/{name}/rollback
- GET /api/v1/environments/{namespace}/{name}/rollback-candidates

Rollback request:
- targetReleaseRef
- reason
- actor
- emergency bool optional

Angular UI:
- rollback candidates
- rollback confirmation dialog
- reason required
- policy warning display

Tests:
- rollback to previous successful release
- rollback to failed release denied
- rollback without digest denied when required
- production rollback requires approval
- emergency rollback audited
- GitOps update idempotent

Docs:
- docs/concepts/rollback.md
- docs/operations/emergency-rollback.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Rollback is auditable.
- Rollback does not mutate previous Releases.
- Production safety rules are enforced.
```
