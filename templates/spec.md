---
demand: NNNN-slug
modules: []              # same as request.md, main module first
updated: YYYY-MM-DD
version: 1               # +1 on every change after the user saw it
approved: false          # true only after the user's explicit OK at the gate
approved_on:             # YYYY-MM-DD, filled at the gate
chunks: []               # every chunk id this spec cites
---

<!--
Template for bezalel/work/NNNN-slug/spec.md: what this demand must deliver.
Written by the analyst. It is the pattern the delivery is built to.
- Frontmatter keys stay in English. Translate the section headings and write
  the content in language.documents. Ids stay as they are.
- Every item has an evidence tag: [confirmed] (cite the chunk id, PRD id or
  the user's answer with its date), [inferred] (say from what) or [gap]
  (also listed under Open questions). Never invent a rule to close a gap.
- Cite rules, never copy them: rule id + chunk id. Exact user-facing texts
  (error messages, labels) are the exception: copy them literally from the
  chunk, because the delivery must show them word for word.
- Each acceptance criterion must be testable by someone who never read the
  sources: concrete values, exact expected result.
- Only what this demand delivers. The rest of the module goes to Out of scope.
- Keep `chunks` equal to the ids cited in the body.
- Remove these comments once the file is filled.
-->

# {{NNNN}} · {{title}}: spec

## Summary
<!-- What the user will be able to do when this is delivered. 2-3 lines. -->
{{summary}} [confirmed] (request.md)

## In scope
- {{what is delivered}} [confirmed] ({{PRD id or chunk id}})

## Out of scope
<!-- What someone could expect here but this demand does not deliver. -->
- {{not delivered}}: {{why or where it goes}} [confirmed] ({{evidence}})

## Business rules
| Rule | What it means for this demand | Chunk |
|---|---|---|
| {{RL-01}} | {{one line}} | {{chunk id}} |

## Acceptance criteria
<!-- One per behavior, numbered AC-01... Given / When / Then with concrete
values. Include the error paths, not only the happy path. -->
- **AC-01** {{title}} [confirmed] ({{rule id}}, {{chunk id}})
  - Given {{state with concrete values}}
  - When {{action}}
  - Then {{exact expected result}}

## Messages and texts
<!-- Literal texts the screen must show, copied from the chunk. -->
| Code | Text | Chunk |
|---|---|---|
| {{VL-01}} | "{{exact message}}" | {{chunk id}} |

## Screens
<!-- What each screen shows and does, in words. No layout here: the
prototype comes after this gate. Follow context.md "Layout and design". -->
- **{{screen}}:** {{fields, actions, what happens after}}. [confirmed] ({{evidence}})

## Knowledge changes
<!-- Only for kind: knowledge. One line per change to a PRD, status, module
index, decision file or an Open gap of context.md: file, what changes, why,
evidence. context.md changes are written here only and applied at the gate. Applied by the
analyst as a draft; a PRD becomes approved and a decision accepted only at
the gate. Chunks and sources never change here. "None" for other kinds. -->
- `{{modules/<module>/prd.md}}`: {{what changes}} [confirmed] ({{evidence}})

## Answers from the user
<!-- Every question answered during this spec: date, question, the user's
answer literally. These answers count as [confirmed] evidence. -->
- {{YYYY-MM-DD}} · {{question}} → "{{answer}}"

## Open questions
<!-- Every remaining [gap]. The spec can be approved with open questions only
if the user explicitly accepts each one; write "accepted at the gate". -->
- [ ] {{question}}
