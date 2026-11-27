---
module: {{module}}       # folder name in bezalel/knowledge/modules/
name: {{display name}}   # in language.documents
state: not-started       # not-started | in-progress | stable
updated: YYYY-MM-DD
---

<!--
Template for bezalel/knowledge/modules/<module>/status.md: what the module
is now. prd.md says what it should be; this file says how far it got.
- Frontmatter keys and state values stay in English.
- Translate the section headings and write the content in language.documents.
  Requirement ids (TRA-R01), chunk ids and file names stay as they are.
- Only what was verified goes here. "Done" needs evidence: the demand that
  delivered it and the file or test that shows it. A claim with no evidence
  is [gap], never "done".
- Keep `state` equal to the module's state in knowledge/index.md:
  not-started (nothing built), in-progress (something built, requirements
  pending), stable (every requirement done and verified).
- Never delete history lines. Correct a wrong line with a new one.
- Remove these comments once the file is filled.
-->

# {{display name}}: status

## Requirements
<!-- One row per requirement in prd.md, same ids, same order. Situation:
pending | partial | done. While prd.md does not exist, write "No PRD yet". -->

| Id | Situation | Evidence |
|---|---|---|
| {{MOD}}-R01 | pending | [gap] nothing built yet |

## What exists
<!-- What is built today: screens, endpoints, tables, tests. One line each,
with the file or folder. "Nothing yet" is valid. -->
- Nothing yet.

## Decisions taken
<!-- Decisions that shape this module, one line each: link to the file in
bezalel/decisions/ when it exists, else the demand where it was made.
"None yet" is valid. -->
- None yet.

## Known issues
<!-- Bugs, limits and debts found and not fixed, with where they were seen.
"None" is valid. -->
- None.

## History
<!-- One line per demand that changed this module, oldest first:
YYYY-MM-DD · demand id · what changed. -->
- {{YYYY-MM-DD}} · module created · state not-started.
