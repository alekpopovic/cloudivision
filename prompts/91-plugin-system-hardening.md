# 91. Plugin System Hardening

**Recommended reasoning level:** `high`

Copy this prompt into Codex when the tracker reaches prompt **91**.

```text
Continue working on the cloudivision project.

Task:
Harden the plugin system.

Goal:
Make provider/plugin registration reliable, discoverable and safe.

Improve:
- plugin metadata
- version compatibility
- capability discovery
- config schema
- health checks
- unsupported feature errors
- plugin documentation links

Plugin metadata:
- name
- type
- version
- apiVersion
- capabilities
- configSchema
- status
- docsURL
- experimental bool

API:
- GET /api/v1/plugins
- GET /api/v1/plugins/{type}/{name}
- GET /api/v1/plugins/{type}/{name}/health
- GET /api/v1/plugins/{type}/{name}/schema

Rules:
- duplicate plugin registration fails
- incompatible plugin version fails
- experimental plugins are clearly marked
- missing plugin returns structured error
- plugin health does not crash API

Angular UI:
- plugin list
- plugin detail
- capability list
- config schema display
- health state

Tests:
- duplicate registration
- incompatible version
- health check failure
- schema endpoint
- plugin UI renders

Docs:
- docs/plugins/index.md
- docs/plugins/plugin-metadata.md

Acceptance criteria:
- go test ./... passes.
- npm run build passes in /web.
- Plugin registry is stable.
- Plugins are visible through API/UI.
```
