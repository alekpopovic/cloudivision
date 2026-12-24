# 90. Provenance and Attestation UI

**Recommended reasoning level:** `medium`

Copy this prompt into Codex when the tracker reaches prompt **90**.

```text
Continue working on the cloudivision project.

Task:
Add provenance and attestation display to Angular UI.

Goal:
Users should be able to inspect how an image was built.

BuildRun detail:
Add Supply Chain tab with:
- image repository
- tag
- digest
- SBOM reference
- scanner result
- signature reference
- provenance reference
- attestation summary
- policy decision

Provenance summary:
- repository URL
- commit SHA
- branch
- pipeline template
- runner pool
- startedAt
- completedAt
- builder
- materials if available

Release detail:
- supply-chain policy result
- deployment allowed/blocked
- missing requirements

UX:
- show warnings for missing SBOM/signature/provenance
- show green state when complete
- copy digest button
- link to artifact if available

Tests:
- Supply Chain tab renders
- missing signature warning
- policy denied display
- digest copy field exists
- release policy status renders

Acceptance criteria:
- npm run build passes.
- npm test passes if configured.
- UI clearly shows supply-chain state.
- UI does not expose secrets.
```
