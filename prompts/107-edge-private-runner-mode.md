# 107. Edge/Private Runner Mode

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **107**.

```text
Continue working on the cloudivision project.

Task:
Design and implement edge/private runner mode skeleton.

Goal:
Support organizations that want builds to run in private networks while using a central control plane.

Concepts:
- private runner group
- outbound-only connection
- job lease
- scoped credentials
- log/artifact streaming
- network restrictions

Runner modes:
- kubernetes-job
- remote-agent
- private-agent

Behavior:
1. Private agent connects outbound to API.
2. Agent polls or receives assigned BuildRuns.
3. Agent receives only scoped secrets.
4. Agent uploads logs/artifacts.
5. Agent updates BuildRun status.
6. Control plane can revoke agent.

Security:
- short-lived tokens
- per-project authorization
- no global secret sync
- audit all assignments
- heartbeat timeout
- stale lease recovery

Docs:
- docs/architecture/private-runner.md
- docs/security/private-runner.md

Implementation:
- skeleton only unless remote runner code is ready
- keep disabled by default

Acceptance criteria:
- private runner docs exist.
- skeleton does not affect default runner mode.
- security risks are documented.
- go test ./... passes if code changes are made.
```
