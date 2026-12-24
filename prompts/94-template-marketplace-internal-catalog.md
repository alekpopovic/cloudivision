# 94. Template Marketplace / Internal Catalog

**Recommended reasoning level:** `medium`

Copy this prompt into Codex when the tracker reaches prompt **94**.

```text
Continue working on the cloudivision project.

Task:
Upgrade the PipelineTemplate catalog into an internal template marketplace.

Goal:
Make reusable templates easier to discover, version and install.

Template metadata:
- name
- displayName
- description
- category
- language/framework
- version
- maintainer
- tags
- parameters
- requiredSecrets
- requiredProviders
- docsURL
- exampleRepoURL

Features:
- list templates
- filter by language/framework
- view template detail
- install template into project
- upgrade installed template
- mark template as experimental/deprecated
- local built-in catalog first
- remote marketplace reserved for future

API:
- GET /api/v1/catalog/templates
- GET /api/v1/catalog/templates/{name}
- POST /api/v1/catalog/templates/{name}/install
- POST /api/v1/catalog/templates/{name}/upgrade

Angular UI:
- template marketplace page
- filters
- template detail
- install flow
- parameter form

Tests:
- list templates
- filter templates
- install template
- upgrade template
- deprecated template warning
- UI renders marketplace

Docs:
- docs/catalog/index.md
- docs/catalog/creating-template.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Catalog supports metadata and versioning.
- UI can install template into project.
```
