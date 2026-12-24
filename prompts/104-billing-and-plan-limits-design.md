# 104. Billing and Plan Limits Design

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **104**.

```text
Continue working on the cloudivision project.

Task:
Design billing and plan limits for future hosted/enterprise mode.

Goal:
Define how cloudivision will meter usage and enforce plan limits.

Create docs:
- docs/product/billing-and-plans.md
- docs/product/usage-metering.md

Plan concepts:
- Free
- Team
- Business
- Enterprise
- Self-hosted Enterprise

Metered usage:
- build minutes
- runner concurrency
- number of projects
- number of users
- log retention
- artifact storage
- remote runner count
- provider integrations
- audit retention
- environments

Plan limits:
- maxProjects
- maxUsers
- maxConcurrentBuilds
- monthlyBuildMinutes
- logRetentionDays
- artifactRetentionDays
- maxRunnerPools
- maxRemoteAgents

Implementation skeleton:
- Plan model
- UsageRecord model
- UsageMeter interface
- LimitEvaluator interface
- NoopBillingProvider

Rules:
- No billing enforcement in self-hosted community mode unless configured.
- Hosted mode can enforce limits.
- Enterprise license can override limits.
- All limit denials should be clear and auditable.

Acceptance criteria:
- billing/plan docs exist.
- usage metering model is documented.
- skeleton interfaces exist if practical.
- no external payment dependency is introduced yet.
- go test ./... passes if code changes are made.
```
