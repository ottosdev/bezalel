---
demand: NNNN-slug
modules: []              # same as spec.md, main module first
updated: YYYY-MM-DD
version: 1               # +1 on every change after the user saw it
prototype: pending       # pending | approved | none (none: the spec has no screens)
prototype_approved_on:   # YYYY-MM-DD, filled when the user approves the prototype
approved: false          # true only after the user's explicit OK at the gate
approved_on:             # YYYY-MM-DD, filled at the gate
chunks: []               # every chunk id this plan cites
---

<!--
Template for bezalel/work/NNNN-slug/plan.md: how this demand will be built.
Written by the architect from an approved spec. The developer and qa build
exactly this.
- Frontmatter keys stay in English. Translate the section headings and write
  the content in language.documents. Ids stay as they are.
- Evidence tags as in the spec: [confirmed] (cite the spec, a chunk id or a
  decision id), [inferred] (say from what) or [gap] (also under Open
  questions). Never widen the scope of the spec.
- Tasks are small: one task, one clear result. Ids T-01, T-02... in build order.
- Every AC of the spec appears in at least one task and one test.
- Paths: an existing file is written as it is; a file to create is marked `new`.
- Cite rules and texts, never copy them. Product code never goes in the plan.
- Remove these comments once the file is filled.
-->

# {{NNNN}} · {{title}}: plan

## Approach
<!-- How it fits the stack and the existing code. 3-6 lines. -->
{{approach}} [confirmed] ({{spec section, stack.md or decision id}})

## Tasks
| Id | Task | Files | ACs | Done when | Who |
|---|---|---|---|---|---|
| T-01 | {{what to build}} | {{path}} (`new`) | {{AC-01, AC-02}} | {{observable proof}} | developer |
| T-02 | {{test for T-01}} | {{path}} (`new`) | {{AC-01}} | {{tests pass}} | qa |

## AC coverage
<!-- One row per AC of the spec. An empty cell is a defect of the plan. -->
| AC | Built in | Tested in |
|---|---|---|
| AC-01 | T-01 | T-02 |

## Prototype
<!-- The approved screens this plan follows: file and the decisions the user
made while reviewing it. "None" if the spec has no screens. -->
- {{prototype/index.html}}: {{what was approved or changed}} [confirmed] ({{answer, date}})

## Risks
- {{what may go wrong}}: {{how the plan handles it}} [inferred] ({{from what}})

## Decisions
<!-- Choices that shape the system beyond this demand, drafted in
bezalel/decisions/ as `proposed` and accepted at the gate. "None" if none. -->
- {{decision id}}: {{one line}}

## Knowledge to update
<!-- Listed only. Applied when the demand is delivered, not now. -->
- `{{modules/<module>/status.md}}`: {{requirement ids and the new situation}}

## Out of the plan
- {{left out}}: {{why or where it goes}} [confirmed] ({{spec section}})

## Answers from the user
- {{YYYY-MM-DD}} · {{question}} → "{{answer, literally}}"

## Open questions
<!-- Every remaining [gap]. The plan can be approved with open questions only
if the user explicitly accepts each one; write "accepted at the gate". -->
- [ ] {{question}}
