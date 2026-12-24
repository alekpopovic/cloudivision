# 86. Advanced GitOps Promotion Flow

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **86**.

```text
Continue working on the cloudivision project.

Task:
Implement advanced GitOps promotion flow.

Goal:
Allow users to promote a build through environments in a controlled way.

Concepts:
- Environment order
- Promotion policy
- Approval policy
- Release lineage

Environment.spec.promotion:
- order int
- nextEnvironmentRef optional
- autoPromote bool
- requiredChecks []string
- requiresApproval bool

API:
- POST /api/v1/releases/{namespace}/{name}/promote
- GET /api/v1/projects/{project}/promotion-path

Behavior:
1. Release in dev can be promoted to staging.
2. Release in staging can be promoted to production.
3. Target environment policy is evaluated.
4. Production requires approval by default.
5. Promotion creates a new Release.
6. Source Release is not mutated.
7. Release lineage is recorded.

Angular UI:
- promotion path visualization
- promote button
- approval state
- release lineage

Tests:
- dev to staging promotion
- staging to production requires approval
- autoPromote disabled by default
- required checks missing blocks promotion
- lineage recorded

Docs:
- docs/concepts/promotion.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Promotion creates new Release.
- Environment policies are respected.
```
