# 84. Remote Runner Registration and Token Rotation

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **84**.

```text
Continue working on the cloudivision project.

Task:
Implement experimental remote runner registration and token rotation.

Goal:
Allow remote agents to register securely without exposing permanent global credentials.

Models:
- RunnerAgent
- RunnerRegistrationToken
- RunnerSession

API:
- POST /api/v1/runner-agents/register
- POST /api/v1/runner-agents/heartbeat
- POST /api/v1/runner-agents/renew-token
- POST /api/v1/runner-agents/revoke

Token rules:
- registration tokens are short-lived
- session tokens are short-lived
- tokens are scoped to organization/project/runnerPool
- tokens can be revoked
- token values are never logged
- only token hash is stored

RunnerAgent fields:
- id
- name
- runnerPoolRef
- labels
- capabilities
- status
- lastHeartbeatAt
- version
- createdAt

Behavior:
1. Admin creates registration token.
2. Agent registers using token.
3. API returns short-lived session token.
4. Agent sends heartbeat.
5. Agent renews token before expiry.
6. Admin can revoke agent.

Tests:
- register with valid token
- expired token rejected
- revoked token rejected
- heartbeat updates status
- token rotation works
- token value redacted

Docs:
- docs/operations/remote-runner.md
- docs/security/remote-runner.md

Acceptance criteria:
- go test ./... passes.
- Remote runner registration is experimental.
- Tokens are short-lived and redacted.
- Existing Kubernetes runner path remains unchanged.
```
