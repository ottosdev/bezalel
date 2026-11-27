---
module: {{module}}       # folder name in bezalel/knowledge/modules/
name: {{display name}}   # in language.documents
updated: YYYY-MM-DD
---

<!--
Template for bezalel/knowledge/modules/<module>/index.md: the chunk catalog
of one module. Created on the first ingest or demand that touches the module.
- Frontmatter keys stay in English.
- Translate the section headings and write the content in language.documents.
  Chunk ids and file names stay as they are.
- Update it on every ingest: add rows, fix summaries. Never delete a row while
  its chunk file exists.
- Summaries must be precise enough to pick a chunk without opening it.
- Remove these comments once the file is filled.
-->

# {{display name}}

## Reading order
Pick chunks by their summary below and open only the ones you need.

## Module files
- [prd.md](prd.md): what the module should be.
- [status.md](status.md): what the module is now.
<!-- While a file does not exist yet, write "(created in a later step)" next
to it instead of the link. -->

## Chunks
<!-- One row per chunk in chunks/, ordered by id. Until the first ingest,
write "None yet" instead of the table. -->

| Id | Kind | Summary | Source | Location |
|---|---|---|---|---|
| [{{module}}-001](chunks/{{module}}-001.md) | rule | {{one line}} | {{file}}.md | {{pages-or-section}} |

## Related chunks
<!-- Chunks that live in another module but also apply here. Never copy them.
Write "None" if there are none. -->

| Id | Module | Why |
|---|---|---|
| [{{other}}-NNN](../{{other}}/chunks/{{other}}-NNN.md) | {{other}} | {{reason}} |
