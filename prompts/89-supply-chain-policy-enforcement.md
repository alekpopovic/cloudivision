# 89. Supply Chain Policy Enforcement

**Recommended reasoning level:** `xhigh`

Copy this prompt into Codex when the tracker reaches prompt **89**.

```text
Continue working on the cloudivision project.

Task:
Enforce supply-chain policies across BuildRuns and Releases.

Goal:
Make SBOM, scanning, signing and digest rules actionable.

Policy checks:
- image digest required
- SBOM required
- signature required
- provenance required
- critical vulnerabilities blocked
- unsigned production release blocked
- mutable latest tag blocked for production
- untrusted base image warning/block if data exists

Environment.spec.policy:
- requireDigest
- requireSBOM
- requireSignature
- requireProvenance
- blockCriticalVulnerabilities
- blockLatestTag
- allowedRegistries []
- allowedBaseImages [] optional

Behavior:
1. Release controller evaluates policy before GitOps update.
2. Policy denial sets Release condition PolicyDenied.
3. API returns policy decision.
4. UI displays violations.
5. Audit event is recorded.
6. Policy bypass requires admin role and audit reason if implemented.

Tests:
- digest missing denied
- SBOM missing denied
- signature missing denied
- critical vulnerability denied
- latest tag denied in production
- allowed registry enforced
- policy denial visible in UI

Docs:
- docs/security/supply-chain-policy.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Policy enforcement works before deployment.
- Violations are visible and auditable.
```
