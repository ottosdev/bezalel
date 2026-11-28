---
bezalel_version: 0.1.0
created: YYYY-MM-DD
mode: new            # new | existing
language:
  conversation: pt-BR   # language of the replies to the user
  documents: pt-BR      # spec, plan, prd, status, delivery, evals
  sources: keep-original
---

<!--
Template for bezalel/context.md. Filled by /bezalel:init. Every agent reads
this file before any task.
- Frontmatter keys stay in English. Never translate or rename them.
- Translate the section headings and write the content in language.documents.
- Tag every item: [confirmed] (user said it or a source shows it, cite it),
  [inferred] (deduced, say from what) or [gap] (unknown: also list it under
  Open gaps). Never invent an answer to fill a section.
- Remove these comments once the file is filled.
-->

# Context

## Goal
<!-- What the system is, in one sentence. -->
- {{goal}} [confirmed]

## Audience
<!-- Who uses it and in what situation. -->
- {{audience}} [confirmed]

## Constraints
<!-- Mandatory or forbidden technologies (database, auth, hosting) and any
other hard limit. Only name them here: details and reasons go in stack.md. -->
- Mandatory: {{mandatory}}
- Forbidden: {{forbidden}}

## Layout and design
<!-- Existing layout pattern or design system, with a link if there is one.
"None yet" is a valid, confirmed answer. -->
- {{layout}}

## Sources
<!-- Client documentation that exists. Each one enters through
/bezalel:ingest and is listed in knowledge/index.md, not here. -->
- {{sources_or_none}}

## Open gaps
<!-- Every [gap] above becomes a question here, for the user to answer. -->
- [ ] {{question}}
