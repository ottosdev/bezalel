---
module: {{module}}       # folder name in bezalel/knowledge/modules/
name: {{display name}}   # in language.documents
updated: YYYY-MM-DD
approved: false          # true only at the gate of a knowledge demand
approved_on:             # YYYY-MM-DD, filled at that gate
chunks: []               # every chunk id this PRD cites: [transactions-002]
---

<!--
Template for bezalel/knowledge/modules/<module>/prd.md: what the module should
be. status.md says what it is now; the PRD never describes code.
- Cite, never copy: point to the rule id and the chunk that holds its text.
- Once approved, the PRD changes only through a knowledge demand.
- Remove these comments once the file is filled.
-->

# {{display name}}: PRD

## Goal
<!-- What this module is for, in one or two sentences. -->
- {{goal}} [confirmed] (context.md)

## Who uses it
<!-- The people or views that use this module (from context.md and chunks). -->
- {{user or view}}: {{what they do here}} [confirmed] ({{chunk id}})

## Requirements
<!-- What the module must let the user do. One line each, numbered with the
module prefix. Each one cites its evidence. -->

| Id | Requirement | Evidence |
|---|---|---|
| {{MOD}}-R01 | {{the user can ...}} | [confirmed] ({{chunk id}}, {{rule id}}) |

## Business rules
<!-- The rules from the sources that this module must obey. Name them and
cite them; their full text stays in the chunk. Group by topic. -->

| Rule | In short | Chunk |
|---|---|---|
| {{RL-01}} | {{one line, in language.documents}} | {{chunk id}} |

## Depends on other modules
<!-- What this module needs from others, and why. "None" is valid. -->
- {{other module}}: {{why}} [confirmed] ({{chunk id}})

## Out of scope
<!-- What this module does NOT do, at least in this version. Cite where the
source or the user says so. -->
- {{not in this module}} [confirmed] ({{chunk id or user's words}})

## Open gaps
<!-- Every [gap] above becomes a question for the user. Remove a line only
when it is answered, and update the item it came from. -->
- [ ] {{question}}
