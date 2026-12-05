---
demand: NNNN-slug        # 4 digits + kebab-case slug in English: 0001-add-transaction
created: YYYY-MM-DD
kind: feature            # feature | change | fix | knowledge | question
modules: []              # main module first: [transactions, credit-cards]
state: spec              # spec | prototype | plan | build | evals | done
quick: false             # true: no prototype; /bezalel:done skips evaluator and security
deep: false              # true: analyst and architect run on opus
sensitive: false         # true: writes or exposes data or money, or changes login or access
---

<!--
Template for bezalel/work/NNNN-slug/request.md: the demand as the user wrote
it, plus the orchestrator's triage. Written once when the demand opens.
- "As the user wrote it" is literal: copy the user's words, in their
  language, without fixing or summarizing. Never edit it later: a new ask from
  the user is a new demand, or a note under "Later messages".
- Triage cites evidence: chunk ids, PRD requirement ids, status lines.
- Keep `state` current: it says which step the demand is in.
- Remove these comments once the file is filled.
-->

# {{NNNN}} · {{short title in language.documents}}

## As the user wrote it
> {{the user's exact words}}

## Triage
<!-- Written by the orchestrator. One line each, with evidence. -->
- **Kind:** {{feature | change | fix | knowledge | question}}, because {{reason}}. [inferred]
- **Main module:** {{module}}. [confirmed] ({{chunk id or index line}})
- **Also touches:** {{other modules or "none"}}. [inferred] ({{why}})
- **PRD requirements involved:** {{TRA-R01, ... or "no PRD yet"}}.
- **Module state now:** {{state}} ({{status.md}}).
- **Sensitive:** {{yes | no}}, because {{reason}}. [inferred]
- **Chunks to read first:** {{ids}}.

## Risks seen at triage
<!-- What could make this demand bigger or harder than it looks: missing
PRD, unapproved PRD, open gaps, cross-module rules. "None" is valid. -->
- {{risk}} [inferred] ({{evidence}})

## Later messages
<!-- New input from the user about this same demand, literal, dated.
"None" until there is one. -->
- None.
