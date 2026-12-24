# 100. v0.3 Final Gate

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **100**.

```text
Continue working on the cloudivision project.

Task:
Perform the v0.3 final gate review.

Goal:
Decide whether cloudivision is ready for v0.3.0.

Run or verify:
- go test ./...
- go vet ./...
- npm ci in /web
- npm run build in /web
- npm test in /web if configured
- helm template charts/cloudivision
- make security-check
- make conformance
- make upgrade-test
- limited make scale-test
- dogfood BuildRun if environment exists

Review v0.3 goals:
1. Organizations and teams
- organization model works
- team memberships work
- project access enforced

2. Runner pools
- RunnerPool CRD works
- Kubernetes runner pool works
- concurrency works
- runner selection works

3. Advanced GitOps
- promotion works
- rollback works
- lineage visible
- environment history reliable

4. Supply-chain
- policies enforced
- UI displays status
- missing requirements block production

5. Plugin/provider
- plugin registry stable
- provider health visible
- provider configuration UI works

6. Enterprise operations
- install profiles exist
- HA docs exist
- backup/restore docs/scripts exist
- observability assets exist

Output:
Create docs/readiness/v0.3-final-gate.md with:
- summary
- pass/fail table
- critical blockers
- high-priority blockers
- non-blocking known issues
- commands run
- test results
- release recommendation:
  - ship
  - ship with known issues
  - do not ship

Acceptance criteria:
- v0.3 final gate document exists.
- It contains clear release recommendation.
- Safe critical fixes are implemented.
- Remaining risks are documented.
```
