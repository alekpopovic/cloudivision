# 106. Multi-Cluster Execution Implementation

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **106**.

```text
Continue working on the cloudivision project.

Task:
Start implementing multi-cluster execution.

Goal:
Allow cloudivision to target runner pools and deployments across multiple Kubernetes clusters.

Prerequisite:
Use existing multi-cluster architecture docs if present.

CRD:
ClusterTarget.spec:
- displayName
- type enum: build, deploy, both
- kubeconfigSecretRef
- context optional
- defaultNamespace
- labels
- enabled

ClusterTarget.status:
- phase
- reachable
- kubernetesVersion
- lastCheckedAt
- conditions

Behavior:
1. Local cluster is always available as default.
2. External cluster targets are optional.
3. Controller can health-check external cluster.
4. RunnerPool can reference ClusterTarget.
5. Environment can reference ClusterTarget for deployment status checks.
6. Do not send secrets to external cluster unless explicitly configured.

API/UI:
- Cluster target list
- Cluster target detail
- health status

Tests:
- local target health
- missing kubeconfig secret
- invalid kubeconfig
- unreachable cluster
- RunnerPool references cluster target

Docs:
- docs/operations/cluster-targets.md
- docs/security/multi-cluster.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Local cluster behavior remains unchanged.
- External cluster support is experimental and documented.
```
