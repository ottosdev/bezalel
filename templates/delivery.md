---
demand: NNNN-slug
created: YYYY-MM-DD
updated: YYYY-MM-DD
spec_version: 1
plan_version: 1
approved: false          # true only after the user's explicit OK at the closing gate
approved_on:             # YYYY-MM-DD, filled at the closing gate
verdict: approved        # approved | warning | blocked
---

<!--
Template for bezalel/work/NNNN-slug/delivery.md: what the demand delivered,
written by the evaluator at closing, read by the user at the closing gate.
- Write for the user, not for a developer: plain words first, ids after.
- Every line has evidence: a handoff, a test count from a command, an eval
  case, a decision id. A claim with no evidence is [gap].
- "Knowledge changes" lists exact changes, file by file. The caller applies
  them as written after the user's OK, and nothing else.
- Frontmatter keys and values stay in English. Translate the section headings
  and write the content in language.documents. Ids stay as they are.
- Drop a section that has nothing to say, except "Verdict".
- Remove these comments once the file is filled.
-->

# {{NNNN}} · {{title}}: delivery

## In short
<!-- 3-5 lines: what the user can do now that they could not before. -->
{{summary}} [confirmed] ({{spec section, handoff}})

## Delivered
| Requirement | Situation | Evidence |
|---|---|---|
| {{TRA-R01}} | {{done | partial}} | {{ACs, tests, EV ids}} |

## Tests and evals
- Tests: {{N}} passing, {{N}} failing ({{command}}, {{handoff file}}).
- ACs covered: {{N}} of {{N}}.
- Evals: {{N}} cases, {{N}} caught, {{N}} escaped, in {{N}} rounds ([evals.md](evals.md)).
- Security: {{N}} checks; findings {{N}} high, {{N}} medium, {{N}} low, fixed or accepted ({{handoff file}}).

## Decisions taken
- [{{id}} · {{title}}](../../decisions/{{file}}) ({{status}})

## How to run
- {{commands, in order}} [confirmed] ({{stack.md or package.json}})

## Open items and risks
<!-- Escaped cases the user accepted, things left for another demand, known
risks. Each with where it goes next. -->
- {{item}}: {{where it goes}} [{{evidence tag}}] ({{from what}})

## Knowledge changes
<!-- Exact changes to apply after the user's OK. One line each. -->
- `knowledge/modules/{{module}}/status.md`: {{requirement}} → {{situation}} ({{evidence}})
- `knowledge/modules/{{module}}/status.md`: state → {{in-progress | stable}}; "What exists" + "{{line}}"; history + "{{line}}"
- `knowledge/index.md`: {{module}} state → {{state}}
- `stack.md`: {{line to add or change}} ({{evidence}})

## Verdict
- {{approved | warning | blocked}}: {{one line: why, and what the user decides}}
