# 83. Remote Runner Agent Architecture

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **83**.

```text
Continue working on the cloudivision project.

Task:
Design remote runner agent architecture.

Goal:
Prepare cloudivision for runners that execute outside the control-plane cluster or inside remote clusters.

Create docs:
- docs/architecture/remote-runner.md
- docs/security/remote-runner.md

Architecture should cover:
1. Control plane
- API
- scheduler
- BuildRun assignment
- runner token issuing
- runner pool status

2. Remote agent
- registration
- polling or websocket mode
- job lease acquisition
- log streaming
- artifact upload
- status updates
- heartbeat

3. Security
- short-lived runner tokens
- token rotation
- per-run scoped credentials
- no global secrets
- runner identity
- runner group restrictions
- audit events
- network egress guidance

4. Failure handling
- agent disconnect
- stale lease
- duplicate execution prevention
- job timeout
- heartbeat timeout
- retry rules

5. MVP decision
- do not make remote runner default
- keep Kubernetes Job runner as default
- remote runner is experimental

Optional code:
- Add interfaces only:
  - RunnerAgent
  - RunLeaseStore
  - RunnerHeartbeatStore

Acceptance criteria:
- remote runner architecture docs exist.
- security model is explicit.
- current Kubernetes Job executor remains default.
- any added code is clearly experimental and tested.
```
