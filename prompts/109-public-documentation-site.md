# 109. Public Documentation Site

**Recommended reasoning level:** `medium`

Copy this prompt into Codex when the tracker reaches prompt **109**.

```text
Continue working on the cloudivision project.

Task:
Create a public documentation site structure.

Goal:
Make cloudivision documentation usable as a public project website.

Options:
- Docusaurus
- VitePress
- MkDocs
- simple static docs site

Choose a lightweight option and document the choice.

Create:
- /docs-site or /website
- docs navigation
- homepage
- getting started
- concepts
- operations
- security
- reference
- examples

Requirements:
- content should reuse existing /docs where practical
- no duplication if avoidable
- search support if easy
- versioned docs plan
- local dev command
- build command
- deploy docs skeleton

Pages:
- Overview
- Quickstart
- First Build
- First Webhook
- First Release
- Architecture
- Security
- Helm Install
- CLI
- API Reference
- Examples

Acceptance criteria:
- docs site builds locally.
- README links to docs site.
- Docs site includes quickstart.
- No existing docs are deleted without replacement.
```
