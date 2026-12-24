# 95. Notification Rules and Routing

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **95**.

```text
Continue working on the cloudivision project.

Task:
Implement notification rules and routing.

Goal:
Send relevant notifications to the right channels without spamming users.

NotificationRule model:
- name
- enabled
- organizationRef
- projectRef optional
- events []
- filters:
  - repositories []
  - environments []
  - phases []
  - severity []
- providerRef
- templateRef optional

Routing behavior:
1. Match event to enabled rules.
2. Apply filters.
3. Send notification through provider.
4. Record delivery status.
5. Retry failed delivery with backoff if practical.
6. Do not block BuildRun/Release controller on notification failure.

Events:
- BuildRunFailed
- BuildRunSucceeded
- ReleaseAwaitingApproval
- ReleaseDeployed
- ReleaseFailed
- PolicyDenied
- WebhookRejected

Angular UI:
- notification rules list
- create/edit rule
- delivery status
- test notification button

Tests:
- rule matching
- repository filter
- environment filter
- disabled rule ignored
- provider failure recorded
- no secret leakage

Docs:
- docs/notifications/rules.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Notification rules work.
- Notification failure does not break core workflows.
```
