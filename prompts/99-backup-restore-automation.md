# 99. Backup/Restore Automation

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **99**.

```text
Continue working on the cloudivision project.

Task:
Automate backup and restore procedures.

Goal:
Operators should be able to back up and restore cloudivision state.

Backup scope:
- CRDs
- custom resources
- Helm values
- PostgreSQL audit/product DB if enabled
- provider configs without exposing secrets
- secret references
- optional actual secrets only with explicit dangerous flag

Create CLI commands or scripts:
- cloudivision backup create
- cloudivision backup restore
- cloudivision backup verify

or scripts:
- hack/backup-create.sh
- hack/backup-restore.sh

Backup format:
- tar.gz
- metadata.json
- resources/
- db/
- helm/
- checksums

Rules:
- do not export secret values by default
- warn before restoring over existing resources
- support dry-run
- backup includes version metadata

Tests:
- backup dry-run
- backup creates archive
- restore dry-run
- no secrets by default
- metadata includes version

Docs:
- docs/operations/backup-restore.md

Acceptance criteria:
- go test ./... passes.
- Backup tool/script exists.
- Restore dry-run exists.
- Secrets are not exported by default.
- Docs include disaster recovery example.
```
