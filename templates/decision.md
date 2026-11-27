---
decision: NNNN-slug      # own 4-digit sequence + kebab-case slug in English
date: YYYY-MM-DD         # when the user made it
demand: NNNN-slug        # the demand where it was made
recorded_in: NNNN-slug   # the demand that wrote this file (may differ)
modules: []              # modules it shapes, main first
status: proposed         # proposed | accepted | superseded
superseded_by:           # decision id, only when status is superseded
---

<!--
Template for bezalel/decisions/NNNN-slug.md: one recorded choice.
- Frontmatter keys and values stay in English. Translate the section headings
  and write the content in language.documents. Ids stay as they are.
- One decision per file. Number: highest in bezalel/decisions/ + 1, or 0001.
- A decision is the user's: quote their words. Never record as a decision
  something the user did not choose; that is a [gap].
- proposed until the gate of the demand that writes it; accepted after.
- Never edit an accepted decision. To change it, write a new one and set the
  old one to superseded, with superseded_by.
- Remove these comments once the file is filled.
-->

# {{NNNN}} · {{the decision in one line}}

## Context
<!-- What question came up, in which demand, and why it needed a choice. -->
{{context}} [confirmed] ({{demand and file}})

## Decision
<!-- What was chosen, precise enough to build and to test. -->
{{decision}}

> "{{the user's exact words}}" ({{YYYY-MM-DD}}, {{demand}})

## Alternatives considered
<!-- Options that were on the table and why they lost. "None" is valid. -->
- {{alternative}}: {{why not}}

## Consequences
<!-- What this changes or limits: requirements, rules, future work. -->
- {{consequence}} ({{PRD id, rule id or chunk id}})

## Where it applies
<!-- The files that rely on this decision. -->
- {{modules/<module>/prd.md, TRA-R03}}
