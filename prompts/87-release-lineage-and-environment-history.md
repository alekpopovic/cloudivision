# 87. Release Lineage and Environment History

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **87**.

```text
Continue working on the cloudivision project.

Task:
Implement release lineage and environment history.

Goal:
Users should understand which image is deployed where and how it got there.

Release.status.lineage:
- sourceBuildRun
- promotedFromRelease
- rollbackOfRelease
- previousRelease
- environmentRef
- imageDigest
- createdBy
- createdAt

Environment.status.history:
- currentRelease
- previousRelease
- lastSuccessfulRelease
- lastFailedRelease
- deployedAt

API:
- GET /api/v1/environments/{namespace}/{name}/history
- GET /api/v1/releases/{namespace}/{name}/lineage

Angular UI:
- environment history page
- release lineage graph or timeline
- current image per environment
- previous successful release

Tests:
- promotion lineage
- rollback lineage
- environment current release update
- failed release does not become current
- history API response

Docs:
- docs/concepts/release-lineage.md
- docs/concepts/environment-history.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Release lineage is visible through API/UI.
- Environment current release is reliable.
```
