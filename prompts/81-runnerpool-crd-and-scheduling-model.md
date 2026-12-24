# 81. RunnerPool CRD and Scheduling Model

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **81**.

```text
Continue working on the cloudivision project.

Task:
Design and implement RunnerPool CRD and scheduling model.

Goal:
Allow BuildRuns to be assigned to different runner pools based on project, labels, capabilities and limits.

Create CRD:
- RunnerPool

RunnerPool.spec:
- displayName
- type enum: kubernetes-job, remote-agent
- enabled bool
- labels map[string]string
- capabilities []string
- namespace optional
- serviceAccountName optional
- maxConcurrentRuns int
- maxQueuedRuns int
- nodeSelector map[string]string optional
- tolerations optional
- resources default resource profile
- securityProfile enum: restricted, baseline, custom
- cacheProfile optional

RunnerPool.status:
- phase
- activeRuns
- queuedRuns
- availableCapacity
- conditions
- observedGeneration

BuildRun.spec:
- runnerPoolRef optional
- runnerSelector:
  - matchLabels
  - requiredCapabilities []

Scheduling behavior:
1. If runnerPoolRef is set, use that pool.
2. If runnerSelector is set, select a compatible pool.
3. If no pool matches, BuildRun becomes Failed or Queued with reason NoRunnerPoolAvailable.
4. Respect maxConcurrentRuns.
5. Update RunnerPool status.
6. Emit events for assignment.

Tests:
- explicit pool assignment
- selector-based assignment
- no matching pool
- pool disabled
- concurrency limit reached
- activeRuns count updated

Docs:
- docs/concepts/runner-pools.md

Acceptance criteria:
- go test ./... passes.
- RunnerPool CRD exists.
- BuildRuns can be assigned to runner pools.
- Existing default runner behavior still works.
```
