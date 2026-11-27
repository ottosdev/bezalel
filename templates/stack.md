---
updated: YYYY-MM-DD
---

<!--
Template for bezalel/stack.md. Filled by /bezalel:init. Read by the agents
that plan, build and test.
- Frontmatter keys stay in English.
- Translate the section headings and write the content in language.documents.
  Technology names, versions and commands stay as they are.
- Tag every choice: [confirmed] (user chose it or the code shows it, cite it),
  [inferred] (deduced, say from what) or [gap] (unknown: ask the user).
- When the user says "suggest one", write the suggestion as [inferred] with
  the reason. It becomes [confirmed] only after the user approves it.
- Never pick a technology the context.md constraints forbid.
- Remove these comments once the file is filled.
-->

# Stack

## Layers
<!-- One row per layer. Drop a row only if the layer does not apply, and say
why in Why. Add rows if needed (queue, cache, storage). -->

| Layer | Choice | Why | Evidence |
|---|---|---|---|
| Language and framework | {{choice}} | {{reason}} | [confirmed] |
| User interface | {{choice}} | {{reason}} | [confirmed] |
| Database | {{choice}} | {{reason}} | [confirmed] |
| Authentication | {{choice}} | {{reason}} | [confirmed] |
| Hosting | {{choice}} | {{reason}} | [confirmed] |
| Tests | {{choice}} | {{reason}} | [confirmed] |

## Commands
<!-- Exact commands, runnable from the project root. Agents run these to
build and test. Unknown command = [gap], never a guess. -->

- Install: `{{install}}`
- Run: `{{run}}`
- Test: `{{test}}`

## Constraints in detail
<!-- Each mandatory or forbidden item named in context.md, with its reason. -->

- {{constraint}}: {{reason}} [confirmed]

## Candidate skills
<!-- Repeated patterns of this stack that could become project skills, one
line each. Only list them here: proposals and approval come later. -->

- {{pattern}}
