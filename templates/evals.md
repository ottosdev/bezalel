---
demand: NNNN-slug
created: YYYY-MM-DD
updated: YYYY-MM-DD
round: 1                 # 1 to 3: the current eval round
cases: 0                 # total cases tried
caught: 0                # cases the app handled as the spec says
escaped: 0               # cases the app did not handle as the spec says
verdict: approved        # approved | warning | blocked
---

<!--
Template for bezalel/work/NNNN-slug/evals.md: the record of trying to break
the delivered demand, written by the evaluator after the build.
- Scope: the delivery only (the app the demand built). Evals of the Bezalel
  agents themselves come later.
- One file per demand. Each new round updates this file: add the round line,
  change the "Result" of the cases it retried, never delete a case.
- Every case comes from the spec: a rule, an AC, a limit, a message. A case
  with no rule or AC behind it is a question, never an "escaped".
- Expected is the spec's literal text. Obtained is what a command or a step
  on the running app showed: never what the code "should" do.
- Data is fake. Never a real person, a real credential or a production base.
- Frontmatter keys and values stay in English. Translate the section headings
  and write the content in language.documents. Ids stay as they are.
- Drop a section that has nothing to say, except "Verdict".
- Remove these comments once the file is filled.
-->

# Evals · {{demand title}}

## Scope
- App: {{how it was run: command, URL}} [{{evidence tag}}]
- Spec: v{{N}} · Plan: v{{N}} · Build: {{N}} tests passing ({{handoff file}})

## Cases
<!-- One row per attempt. Attack kinds: invalid value (negative, zero, huge,
malformed), invalid date (impossible, out of range, wrong format), empty or
blank field, very long text, duplicate, wrong order of steps, reload or back
in the middle of a flow. Pick the ones the spec has rules for.
Result: caught | escaped | not-tested (say why in "Obtained"). -->

| Id | Attack | Rule or AC | Expected | Obtained | How it was proven | Result |
|---|---|---|---|---|---|---|
| EV-01 | {{what was tried}} | {{VL-01, AC-07}} | "{{spec text}}" | {{what happened}} | {{command or screen step}} | {{caught}} |

## Escaped
<!-- One line per escaped case, for the developer or the user. Cause:
code (the app does not do what the spec says), test (no test covers it;
qa adds one), spec (the spec has no answer; it becomes a question). -->
- EV-{{NN}}: expected "{{spec text}}", got "{{obtained}}". Cause: {{code | test | spec}} [{{evidence tag}}]

## Rounds
<!-- One line per round. A round retries the escaped cases after a fix.
After round 3 with a case still escaped, stop: the case goes to the user,
who decides (fix later, accept, change the spec). -->
- Round {{N}} · YYYY-MM-DD: {{N}} cases, {{N}} caught, {{N}} escaped ({{EV ids}}). {{fixed by handoff NN | sent to the user}}

## Open questions
- {{question}} (EV-{{NN}}), suggestion: {{suggestion or "none"}}

## Verdict
- {{approved | warning | blocked}}: {{one line: approved = every case caught;
  warning = escaped cases the user accepted or must decide; blocked = the app
  could not be run or tested, and what is missing}}
