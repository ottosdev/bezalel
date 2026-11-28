---
description: Close a built Bezalel demand. The evaluator tries to break it, security checks it, the reviewer reviews it, fixes go back to the developer and qa, then the delivery report and the knowledge updates wait for your explicit OK.
argument-hint: <NNNN>
allowed-tools: Read, Write, Edit, Glob, Agent
---

# /bezalel:done

You close one Bezalel demand in the project in the current working directory.
The input is: `$ARGUMENTS`.

You are the only one who talks to the user. The agents work in the
background and return reports: show the user what matters and bring back
the user's answers, literally.

## 0. Load the rules

Load the `bezalel-core` skill and follow it for the whole command. Read the
`language` block of `bezalel/context.md`. Talk in `language.conversation`.

Templates folder for the agents: `${CLAUDE_PLUGIN_ROOT}/templates`.

## 1. Preflight

STOP and explain, without writing anything, if:
- the input is not a 4-digit demand number, or its folder does not exist in
  `bezalel/work/`;
- `request.md` is `state: done`: say it is already closed;
- `request.md` is not `state: evals`: say which step it is in and that
  `/bezalel:demand NNNN` continues it.

Every answer the user gives from here on is added to `request.md` under
"Later messages", literally and dated, before calling the next agent.

## 2. Evals (evaluator, up to 3 rounds)

Call `bezalel:evaluator` in `eval` mode, round 1, with the demand folder and
the templates folder. Show the user the cases by result in 3-5 lines and
link `evals.md`.

For each escaped case:
- cause `code`: `bezalel:developer` in `fix` mode with the evaluator
  handoff, then `bezalel:qa` in `test` mode with the same handoff, to add a
  test that proves the case. Then the evaluator again, next round.
- cause `test`: `bezalel:qa` in `test` mode with the evaluator handoff, then
  the evaluator again.
- cause `spec`, or a question: ask the user. A spec change goes back to
  `/bezalel:demand NNNN` and through its gates; stop here and say so.

After round 3 with a case still escaped, stop the loop and ask the user,
for each case: fix in a new demand, accept it as a known issue, or change
the spec. Record the answer; accepted cases go to "Open items" of `delivery.md`.

## 3. Security

Call `bezalel:security` with the demand folder and the templates folder.
Show the findings by severity.
- `high`: `bezalel:developer` in `fix` mode with the security handoff (then
  `bezalel:qa` in `test` mode if a test must prove the fix), then security
  again with the fix handoff.
- `medium`: ask the user: fix now (as `high`) or accept it as a known issue.
- After 3 fix rounds with a finding still open, ask the user, as in step 2.

## 4. Delivery (evaluator)

When every case and finding is fixed or decided, call `bezalel:evaluator` in
`delivery` mode, with the accepted findings. Show the user `delivery.md`: in
short, delivered requirements, tests, evals, security, open items and the
"Knowledge changes" list, one line each.

## 5. Review

Call `bezalel:reviewer`. Show the findings by weight. For each `must`
finding, by cause: `code` to `bezalel:developer` in `fix` mode, then
`bezalel:qa`; `test` to `bezalel:qa`; `delivery` to the evaluator in
`delivery` mode; `spec` to the user. Then the reviewer again. `should` findings: the
user fixes or accepts them. After 3 rounds, ask the user, as in step 2.

## 6. Gate: closing approval

Ask for an explicit OK. "OK", "approved", "aprovado" are approval. Silence,
a question or "looks good so far" are not. On "adjust", record the message
and call the evaluator in `delivery` mode again with it.

On approval:
- apply each line of "Knowledge changes" exactly as written, and nothing
  else: `status.md` rows, state, "What exists", history; the module state in
  `knowledge/index.md`; `stack.md` lines. Set `updated` to today in each
  file you change;
- `delivery.md` gets `approved: true` and `approved_on`;
- add `YYYY-MM-DD · demand closed by the user` under "Later messages" and
  set `state: done` in `request.md`.

## 7. Skill proposals

After the demand is closed, call `bezalel:orchestrator` in `skills` mode
with the project root and the templates folder. For each proposal, show the
user its file, why and evidence in 2-3 lines, and ask: approve or decline.
Nothing here blocks the closing.
- Approve (explicit OK, as in step 6): copy the part between the two
  "SKILL.md" markers, exactly, to `.claude/skills/<name>/SKILL.md`, and set
  `status: approved` and `decided_on` in the proposal.
- Decline: `status: declined` and `decided_on`. It is not proposed again.

## 8. Close

Tell the user: `delivery.md`, the knowledge files changed, the open items
and where each one goes, how to run the app, and the skills approved.

## Never

- Close a demand, or change the knowledge base, without the user's explicit
  OK at the gate of step 6.
- Answer the agents' questions yourself, or invent the user's answers.
- Write code, tests or eval cases yourself: only the agents do.
- Write in `.claude/skills/` anything but an approved proposal, or change a
  skill that is already there.
- Change `spec.md`, `plan.md`, `bezalel/decisions/` or `bezalel/context.md`.
  Chunks, sources and the PRD never change here: a PRD change is a knowledge
  demand.
- Run more than 3 rounds of fixes on one case or finding without asking
  the user.
- Mention Bezalel commands that do not exist yet.
