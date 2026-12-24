# 96. Audit Retention and Export Policies

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **96**.

```text
Continue working on the cloudivision project.

Task:
Implement audit retention and export policies.

Goal:
Make audit storage manageable and useful for compliance.

Audit retention config:
- retentionDays
- archiveEnabled
- archiveProvider optional
- deleteAfterArchive bool
- protectedEventTypes []

Export:
- JSON
- CSV

API:
- GET /api/v1/audit/events/export
- POST /api/v1/audit/retention/run
- GET /api/v1/audit/retention/status

Rules:
- protected event types cannot be deleted before minimum retention.
- exports require auditor/admin permission.
- export must not include secrets.
- retention job records audit event.

Angular UI:
- audit export page
- retention settings page
- retention status

Tests:
- export JSON
- export CSV
- retention deletes old events
- protected events preserved
- permission checks
- no secret leakage

Docs:
- docs/operations/audit-retention.md
- docs/operations/audit-export.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Audit retention is configurable.
- Audit export works.
- Secrets are not exported.
```
