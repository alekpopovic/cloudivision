# 93. Provider Health and Capability Checks

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **93**.

```text
Continue working on the cloudivision project.

Task:
Implement provider health and capability checks.

Goal:
cloudivision should tell users whether configured integrations are usable.

ProviderHealth:
- healthy bool
- status enum: healthy, degraded, unavailable, unknown
- message
- checkedAt
- latencyMs optional
- capabilities []
- errors []

Health checks:
- Git provider can authenticate
- Registry provider can authenticate
- Registry provider can push/pull or verify repository access if safe
- GitOps provider can read repo/application status
- Secret provider can resolve required test secret
- Notification provider can validate endpoint without sending real notification if possible
- Supply-chain tool binaries are available when required

API:
- GET /api/v1/providers/health
- POST /api/v1/providers/{type}/{name}/health-check

Controller behavior:
- Do not block all BuildRuns because optional provider is unhealthy.
- Block only when required provider for that operation is unavailable.
- Surface provider failures in BuildRun/Release status.

Angular UI:
- provider health dashboard
- provider failure details
- affected projects if known

Tests:
- healthy provider
- unavailable provider
- degraded provider
- required provider unavailable blocks operation
- optional provider unavailable does not block operation

Docs:
- docs/operations/provider-health.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Provider health is visible through API/UI.
- Required provider failures produce clear status reasons.
```
