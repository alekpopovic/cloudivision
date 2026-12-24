# 82. Kubernetes Runner Pool Implementation

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **82**.

```text
Continue working on the cloudivision project.

Task:
Implement the kubernetes-job RunnerPool executor.

Goal:
Use RunnerPool configuration when creating Kubernetes runner Jobs.

Behavior:
1. BuildRun controller resolves RunnerPool.
2. JobExecutor uses RunnerPool configuration:
- namespace
- serviceAccountName
- nodeSelector
- tolerations
- resources
- security profile
- concurrency limits
3. RunnerPool status is updated:
- activeRuns
- queuedRuns
- availableCapacity
4. If pool is full:
- BuildRun phase=Queued
- condition RunnerPoolCapacityUnavailable
5. If pool becomes available:
- queued BuildRun can start
6. If pool disabled:
- new BuildRuns are blocked with clear reason

Security:
- RunnerPool cannot enable privileged mode unless global config explicitly allows it.
- no docker.sock
- no hostPath by default
- least-privilege ServiceAccount

Angular UI:
- RunnerPool list
- RunnerPool detail
- active/queued runs
- capacity display

Tests:
- Job uses pool service account
- Job uses pool nodeSelector/tolerations
- full pool queues BuildRun
- disabled pool blocks BuildRun
- security restrictions enforced

Docs:
- docs/concepts/runner-pools.md
- docs/operations/runner-pools.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- RunnerPool settings affect runner Jobs.
- Capacity behavior works.
- Security baseline remains intact.
```
