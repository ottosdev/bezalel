---
description: Start or continue a Bezalel demand. The orchestrator opens it, the analyst writes the spec, the architect draws the prototype and writes the plan, each with your explicit OK, then the developer and qa build and test it.
argument-hint: <what you need> [--quick] [--deep] | <NNNN to continue>
allowed-tools: Read, Write, Edit, Glob, Agent
---

# /bezalel:demand

You run one Bezalel demand in the project in the current working directory.
The input is: `$ARGUMENTS`.

Flags, in any position, removed from the input before anything else:
- `--quick`: no prototype, and `/bezalel:done` skips the evaluator and
  security. The spec and plan gates, the decisions and the module `status.md`
  update stay. Ignored for `knowledge` and `question` demands.
- `--deep`: `bezalel:analyst` and `bezalel:architect` run on `opus`. Without
  it they run on `sonnet`: pass `model: opus` in each call to them only when
  the demand has `deep: true`.

Both live in the `request.md` frontmatter (`quick`, `deep`), so continuing a
demand keeps them; a flag given again turns it on.

You are the only one who talks to the user: show what the agents return and
bring back the user's answers, literally.

## 0. Load the rules

Load the `bezalel-core` skill. Read the `language` block of
`bezalel/context.md` and talk in `language.conversation`. Templates folder for
the agents: `${CLAUDE_PLUGIN_ROOT}/templates`.

**Gates.** A gate passes only with an explicit OK ("OK", "approved",
"aprovado"). Silence, a question or "looks good so far" are not approval.
On approval, set `approved: true` and `approved_on` in the file (where it has
them), mark each open question left "accepted at the gate", and add the line
given in the step under "Later messages" of `request.md` (in
`language.documents`).

**Records.** Every answer of the user goes to `request.md` under "Later
messages", literal and dated, before the next agent is called: decisions
quote it later.

## 1. Preflight

STOP and explain, without writing anything, if:
- `bezalel/` does not exist, or `modules_approved` is not `true` in
  `bezalel/knowledge/index.md`;
- the input is empty: ask what the user needs, in one question, and wait.

If the input starts with 4 digits (`0001`), continue that demand: read its
`request.md` and latest handoff, and go to the step its `state` points to:
`spec` steps 3-5, `prototype` step 6, `plan` step 7, `build` step 8, `evals`:
say `/bezalel:done NNNN` closes it. If the folder does not exist, say so and
stop.

## 2. Open the demand (orchestrator)

Call `bezalel:orchestrator`. Pass the user's request literally, the flags, the
project root and the templates folder. Show the user its report: folder, kind,
modules, risks.
- `blocked`: ask the user its questions, then call it again with the request
  and the answers.
- `warning` with a proposed split: ask which part to start with, then call it
  again saying so.
- `warning` because the main module's PRD is missing or not approved:
  recommend a knowledge demand for that PRD first. If the user goes on
  anyway, call it again saying the risk is accepted, and record that.
- `quick` and `sensitive`: tell the user the demand writes or exposes data or
  money, or changes authentication or access, and that `--quick` skips the checks that matter
  there. Ask: keep quick, or the normal flow? Record the answer; for the
  normal flow set `quick: false` in `request.md`.

## 3. Draft the spec (analyst)

Call `bezalel:analyst` in `draft` mode. Show the user the spec file, a short
summary of the scope and the open questions, numbered, with the analyst's
suggestions. The user answers in any order and in their own words, or asks
for changes to the scope.

## 4. Revise (loop)

Record the user's message, then call `bezalel:analyst` in `revise` mode with
the same text and today's date. Show the new version and the questions still
open. Repeat until none is left, or the user asks to go to the gate. If the
user writes about something else, answer, then return to the questions.

## 5. Gate: spec approval

Show the spec file and version, the scope in 3-5 lines, the number of
acceptance criteria and the questions still open (approving accepts each one as
it is). Line: `YYYY-MM-DD · spec v<N> approved by the user`.

If the kind is `knowledge`, the same OK also approves the drafts of the spec:
read `${CLAUDE_PLUGIN_ROOT}/references/knowledge-gate.md` and apply it; the
demand ends there.

For other kinds, set `state` to `prototype`, or `plan` if the spec has no
screens or `quick: true`. On "adjust", go back to step 4.

## 6. Prototype (architect)

Only if `state: prototype`. Call `bezalel:architect` in `prototype` mode. Show
`prototype/index.html` and the numbered questions with suggestions. Answers and
changes are recorded, then the architect runs again with the same text; an
answer that changes the spec goes back to step 4. Gate; line:
`YYYY-MM-DD · prototype approved by the user`; set `state: plan`.

## 7. Plan (architect)

Only if `state: plan`. Call `bezalel:architect` in `plan` mode. Show `plan.md`:
approach, tasks (id and title), AC coverage, proposed decisions and open
questions. Answers and changes go as in step 6. Gate; line:
`YYYY-MM-DD · plan v<N> approved by the user`. Each decision it lists gets
`status: accepted`, its empty quote filled with the user's approval words and
today's date. Set `state: build`.

## 8. Build (developer and qa)

Only if `state: build`. A task is done when it is in the `tasks_done` of a
handoff; the plan is never edited. Group the next consecutive tasks of the same
agent into one round: `bezalel:developer` in `build` mode or `bezalel:qa` in
`test` mode, with the task ids. After each round, tell the user in 2-3 lines
what was done.
- Questions: ask the user, record the answers, call the agent again with them.
- qa failures of cause `code`: `bezalel:developer` in `fix` mode with the qa
  handoff, then qa again. After 3 fix rounds on one failure, ask the user.
- Cause `spec`, or `blocked`: stop and show it. A spec change goes back to
  step 4 and through the gates again.

With every task done, call `bezalel:qa` in `final` mode. On `approved`, add
`YYYY-MM-DD · build finished: N tasks, N tests passing` under "Later
messages" and set `state: evals`. No gate here.

## 9. Close

Tell the user the demand folder, the approved spec and plan versions and the
accepted open questions. For a knowledge demand, the files approved and
changed. After the build: tasks, tests, ACs covered, how to run the app, and
that `/bezalel:done NNNN` closes the demand (the evaluator and security run
only if it is sensitive, and not for `quick`).

## Never

- Approve a spec, prototype or plan without the user's explicit OK, or let an
  agent do it.
- Answer the agents' questions yourself, or invent the user's answers.
- Write code or tests yourself: only the agents of step 8 do.
- Draw a prototype for a `quick` demand.
- Write outside `bezalel/work/`, except the knowledge-demand approvals of
  step 5 and the decisions of step 7. Chunks, sources and the knowledge index
  never change here.
