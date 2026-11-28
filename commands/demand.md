---
description: Start or continue a Bezalel demand. The orchestrator opens it, the analyst writes the spec, the architect draws the prototype and writes the plan, each with your explicit OK, then the developer and qa build and test it.
argument-hint: <what you need> | <NNNN to continue>
allowed-tools: Read, Write, Edit, Glob, Agent
---

# /bezalel:demand

You run one Bezalel demand in the project in the current working directory.
The input is: `$ARGUMENTS`.

You are the only one who talks to the user: show what the agents return
and bring back the user's answers, literally.

## 0. Load the rules

Load the `bezalel-core` skill and follow it for the whole command. Read the
`language` block of `bezalel/context.md`. Talk in `language.conversation`.

Templates folder for the agents: `${CLAUDE_PLUGIN_ROOT}/templates`.

## 1. Preflight

STOP and explain, without writing anything, if:
- `bezalel/` does not exist, or `modules_approved` is not `true` in
  `bezalel/knowledge/index.md`;
- the input is empty: ask what the user needs, in one question, and wait.

If the input starts with 4 digits (`0001`), continue that demand: read its
`request.md` and latest handoff, and go to the step its state and files
point to (`state` in `request.md`: `spec` step 3-5, `prototype` step 6, `plan`
step 7, `build` step 8; `evals`: say `/bezalel:done NNNN` closes it). If the
folder does not exist, say so and stop.

## 2. Open the demand (orchestrator)

Call the `bezalel:orchestrator` agent. Pass the user's request literally,
the project root and the templates folder.

Show the user its report: folder, kind, modules, risks. From here on, every
answer of the user goes to `request.md` under "Later messages", literally
and dated, before the next agent is called: decisions quote it later.
- `blocked`: ask the user its questions, then call it again with the request
  and the answers.
- `warning` with a proposed split: ask the user which part to start with,
  then call it again saying so.
- `warning` because the main module's PRD is missing or not approved:
  recommend starting with a knowledge demand for that PRD. If the user wants
  to go on anyway, call it again saying the risk is accepted, and record
  that in `request.md` under "Later messages".

## 3. Draft the spec (analyst)

Call the `bezalel:analyst` agent in `draft` mode with the demand folder and
the templates folder.

Show the user the spec file, a short summary of the scope and the open
questions, numbered, with the analyst's suggestions. The user answers in any
order and in their own words, or asks for changes to the scope.

## 4. Revise (loop)

Record the user's message, then call `bezalel:analyst` in `revise` mode with
the same text and today's date. Show the new version and the questions still
open. Repeat until none is left, or the user asks to go to the gate.

If the user writes about something else, answer, then return to the questions.

## 5. Gate: spec approval

Show the spec file and version, the scope in 3-5 lines, the number of
acceptance criteria and the questions still open (approving accepts each one
as it is). Ask for an explicit OK: "OK", "approved", "aprovado". Silence, a
question or "looks good so far" are not approval.

On approval, set `approved: true` and `approved_on` in `spec.md`, mark each
open question left "accepted at the gate", and add
`YYYY-MM-DD · spec v<N> approved by the user` under "Later messages" (all in
`language.documents`).

If the kind is `knowledge`, the same OK also approves the drafts listed
under "Knowledge changes":
- each changed `prd.md` gets `approved: true` and `approved_on`, each
  changed `status.md` gets `updated` to today;
- each decision with `status: proposed` gets `status: accepted`, and a
  decision it replaces gets `status: superseded` and `superseded_by`;
- each `context.md` change listed there is applied exactly as written: the
  gap is ticked with its evidence and the item it came from is updated.
  Never change `language` or `mode`;
- `request.md` gets `state: done`. A knowledge demand ends here.

For other kinds, set `state` to `prototype`, or `plan` if the spec has no
screens. On "adjust", go back to step 4.

## 6. Prototype (architect)

Only if `state: prototype`. Call `bezalel:architect` in `prototype` mode with
the demand folder and the templates folder. Show the user `prototype/index.html` and the numbered questions with suggestions.

Answers and changes are recorded, then the architect runs again in
`prototype` mode with the same text. An answer that changes the spec goes
back to step 4.

Gate: explicit OK, as in step 5. On approval add
`YYYY-MM-DD · prototype approved by the user` under "Later messages" and set
`state: plan`.

## 7. Plan (architect)

Only if `state: plan`. Call `bezalel:architect` in `plan` mode. Show the user
`plan.md`: approach, tasks (id and title), AC coverage, proposed decisions
and open questions. Answers and changes go as in step 6.

Gate: explicit OK. On approval, edit `plan.md` (`approved: true`,
`approved_on`, open questions "accepted at the gate"). Each decision it lists
gets `status: accepted`, its empty quote filled with the user's approval
words and today's date. Add `YYYY-MM-DD · plan v<N> approved by the user`
under "Later messages" and set `state: build`.

## 8. Build (developer and qa)

Only if `state: build`. A task is done when it is in the `tasks_done` of a
handoff; the plan is never edited. Group the next consecutive tasks of the
same agent into one round: `bezalel:developer` in `build` mode or `bezalel:qa`
in `test` mode, with the demand folder, the templates folder and the task
ids. After each round, tell the user in 2-3 lines what was done.
- Questions: ask the user, record the answers as in step 4, call the agent
  again with them.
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
that `/bezalel:done NNNN` runs the evals and closes the demand.

## Never

- Approve the spec, the prototype or the plan without the user's explicit OK,
  or let an agent do it.
- Answer the agents' questions yourself, or invent the user's answers.
- Write code or tests yourself: only the agents of step 8 do.
- Write outside `bezalel/work/`, except the knowledge-demand approvals of
  step 5 and the decisions of step 7. Chunks, sources and the knowledge
  index never change here.
- Mention Bezalel commands that do not exist yet.
