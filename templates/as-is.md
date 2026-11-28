---
module: {{module}}       # folder name in bezalel/knowledge/modules/
name: {{display name}}   # in language.documents
updated: YYYY-MM-DD
read_at: {{commit or "no git"}}   # the code version this file describes
---

<!--
Template for bezalel/knowledge/modules/<module>/as-is.md: what the existing
code of one module does today, read by /bezalel:init in an existing project.
- Describe the code, not the wish: what it does is as-is, what it should do
  is the PRD. A behavior the code has and no document asks for is still
  written here, tagged [confirmed] with its file.
- Every line cites a file and, when it helps, a line: `src/app/page.tsx:12`.
  Something seen only by name (a folder, a route) is [inferred].
- Never paste code. One line per behavior, rule or table.
- Frontmatter keys stay in English. Translate the section headings and write
  the content in language.documents. File paths stay as they are.
- Drop a section that has nothing to say. "Nothing found" is valid.
- Remove these comments once the file is filled.
-->

# {{display name}}: as-is

## In short
<!-- 2-4 lines: what this module does for the user today. -->
{{summary}} [{{evidence tag}}] ({{files}})

## Screens and routes
- {{route or screen}}: {{what the user sees and does}} [confirmed] (`{{file}}`)

## Actions and endpoints
- {{action, endpoint or job}}: {{input → effect}} [confirmed] (`{{file}}:{{line}}`)

## Data
- {{table or collection}}: {{main fields, keys, constraints}} [confirmed] (`{{schema or migration file}}`)

## Rules found in the code
<!-- Validations, limits, calculations, messages. These are candidates for
the PRD: the user confirms them later, the code alone does not make them
right. -->
- {{rule}}: {{what it checks or computes}}; message "{{text, if any}}" [confirmed] (`{{file}}:{{line}}`)

## Tests
- {{test file or suite}}: {{what it covers}}, {{N}} tests [confirmed] (`{{file}}`)
- Not covered: {{behavior}} [inferred] ({{why}})

## Depends on
- {{other module or service}}: {{how}} [{{evidence tag}}] (`{{file}}`)

## Doubts
<!-- What the code does that may be a bug, dead code or a missing piece.
Each becomes a question for the user. -->
- [ ] {{question}} (`{{file}}:{{line}}`)
