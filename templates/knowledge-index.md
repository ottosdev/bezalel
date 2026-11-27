---
updated: YYYY-MM-DD
modules_approved: false   # true only after the user approves the module map
---

<!--
Template for bezalel/knowledge/index.md: the module map of the project.
Filled by /bezalel:init. Always the first file read when looking for knowledge.
- Frontmatter keys stay in English.
- Translate the section headings and write the content in language.documents.
- Module folder names are English kebab-case (transactions). The Name column
  is the display name in language.documents (Lançamentos).
- Tag every module: [confirmed] (user named it or a source shows it, cite it),
  [inferred] (deduced, say from what) or [gap] (unclear: ask the user).
- State uses the status.md values: not-started | in-progress | stable.
  In a new project every module starts as not-started.
- Module folders are created on first need (ingest or demand), not here.
- Remove these comments once the file is filled.
-->

# Knowledge index

## Reading order
Read this file, then `modules/<module>/index.md`, then only the chunk you need.
Project terms are in [glossary.md](glossary.md).

## Modules
<!-- One row per module. Keep modules cohesive: one business area each. -->

| Module | Name | Purpose | State | Evidence |
|---|---|---|---|---|
| {{module-folder}} | {{display name}} | {{one sentence}} | not-started | [confirmed] |

## Sources
<!-- One row per document ingested into sources/. Until the first ingest,
write "None yet" instead of the table. -->

| Source | File | Modules | Ingested |
|---|---|---|---|
| {{original file name}} | `sources/{{file}}.md` | {{module-folder}} | YYYY-MM-DD |
