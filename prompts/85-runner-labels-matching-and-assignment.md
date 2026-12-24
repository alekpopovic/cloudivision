# 85. Runner Labels, Matching and Assignment

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **85**.

```text
Continue working on the cloudivision project.

Task:
Implement runner label matching and BuildRun assignment.

Goal:
Allow BuildRuns to request specific runner capabilities.

BuildRun.spec.runnerSelector:
- matchLabels map[string]string
- requiredCapabilities []string
- preferredCapabilities []string optional

RunnerPool.spec:
- labels
- capabilities

RunnerAgent:
- labels
- capabilities

Scheduler behavior:
1. BuildRun with explicit runnerPoolRef uses that pool if allowed.
2. BuildRun with selector finds compatible enabled pool.
3. Required capabilities must be satisfied.
4. Preferred capabilities influence choice if multiple pools match.
5. If no pool matches:
   - phase=Queued or Failed depending on policy
   - reason NoMatchingRunner
6. Assignment is recorded:
   - BuildRun.status.runner.poolRef
   - BuildRun.status.runner.agentRef optional
   - condition RunnerAssigned

Tests:
- exact label match
- missing label
- required capability match
- required capability missing
- preferred capability ranking
- no matching runner
- disabled runner pool ignored

Angular UI:
- show assigned runner pool
- show runner requirements
- runner pool capability display

Docs:
- docs/concepts/runner-selection.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Runner selection is deterministic.
- BuildRun status shows assignment.
```
