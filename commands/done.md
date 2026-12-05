---
description: Close a built Bezalel demand. The evaluator and security check it when it writes or exposes data or money, or changes authentication or access, the reviewer reviews it, fixes go back to the developer and qa, then the delivery report and the knowledge updates wait for your explicit OK.
argument-hint: <NNNN> [--full] [--rounds 2|3]
allowed-tools: Read, Write, Edit, Glob, Agent
---

# /bezalel:done

You close one Bezalel demand in the project in the current working directory.
The input is: `$ARGUMENTS`.

Flags, removed from the input first: `--full` runs the evaluator and security
even when they would be skipped; `--rounds 2` or `--rounds 3` allows that many
review rounds, only when the user asks.

You are the only one who talks to the user. The agents return reports: show
what matters and bring back the user's answers, literally. Every answer is
added to `request.md` under "Later messages", literal and dated, before the
next agent is called.

## 0. Load the rules

Load the `bezalel-core` skill. Read the `language` block of
`bezalel/context.md` and talk in `language.conversation`. Templates folder for
the agents: `${CLAUDE_PLUGIN_ROOT}/templates`.

**Gate.** It passes only with an explicit OK ("OK", "approved", "aprovado").
Silence, a question or "looks good so far" are not approval.

**Fixing.** Cause `code`: `bezalel:developer` in `fix` mode with the agent's
handoff, then `bezalel:qa` in `test` mode with the same handoff, to add a test
that proves it. Cause `test`: `bezalel:qa` in `test` mode. Cause `delivery`:
`bezalel:evaluator` in `delivery` mode. Cause `spec`, or a question: the user;
a spec change goes back to `/bezalel:demand NNNN` and through its gates: stop
here and say so. After 3 fix rounds on one case or finding, stop and ask the
user, for each: fix in a new demand, accept it as a known issue, or change the
spec. Record the answer; accepted ones go to "Open items" of `delivery.md`.

## 1. Preflight

STOP and explain, without writing anything, if:
- the input is not a 4-digit demand number, or its folder does not exist in
  `bezalel/work/`;
- `request.md` is `state: done`: say it is already closed;
- `request.md` is not `state: evals`: say which step it is in and that
  `/bezalel:demand NNNN` continues it.

## 1b. Which checks run

Steps 2 (evals) and 3 (security) run only with `--full`, or when `request.md`
has `quick: false` and the demand is sensitive: `sensitive: true` in
`request.md`, or the spec, the plan or the changed files show it writes,
changes or deletes stored data or money (a schema, a migration, a write, a
calculation of amounts), changes authentication or access (login, sessions,
permissions), or exposes data in a new place (endpoint, export, log, public
page). Only reading existing data on an existing screen, or changing layout
or text, is not sensitive. `quick: true` skips them unless `--full`.

If skipped, say so in one line with the reason, record
`YYYY-MM-DD · evals and security skipped: <reason>` under "Later messages"
and go to step 4. If the user answers "run them", they run.

## 2. Evals (evaluator, up to 3 rounds)

Call `bezalel:evaluator` in `eval` mode, round 1. Show the cases by result in
3-5 lines and link `evals.md`. For each escaped case, fix it as in step 0, then
call the evaluator again, next round. After round 3 with a case still escaped,
ask the user as in step 0.

## 3. Security

Call `bezalel:security`. Show the findings by severity.
- `high`: fix it as in step 0, then call security again with the fix handoff.
- `medium`: ask the user: fix now (as `high`) or accept it as a known issue.

## 4. Delivery (evaluator)

When every case and finding is fixed or decided, call `bezalel:evaluator` in
`delivery` mode, with the accepted findings, or with `checks: skipped` and the
reason if step 1b skipped steps 2 and 3 (also in later `delivery` calls). Show
`delivery.md` in short: delivered requirements, tests, evals, security, open
items and the "Knowledge changes" list, one line each.

## 5. Review (1 round by default)

Call `bezalel:reviewer`. Show the findings by weight. Each `must` finding is
fixed as in step 0. `should` findings: the user fixes or accepts them.

A round is one reviewer pass. By default there is 1: after the fixes of its
`must` findings, the `bezalel:qa` run is the check, and a failure there goes
to the user. With `--rounds N`, call the reviewer again with the fix handoff
after each fix, up to N rounds. A `must` finding still open after the last
round: ask the user, as in step 0.

## 6. Gate: closing approval

Ask for an explicit OK. On "adjust", record the message and call the evaluator
in `delivery` mode again with it. On approval:
- apply each line of "Knowledge changes" exactly as written, and nothing
  else: `status.md` rows, state, "What exists", history; the module state in
  `knowledge/index.md`; `stack.md` lines. Set `updated` to today in each
  file you change;
- `delivery.md` gets `approved: true` and `approved_on`;
- add `YYYY-MM-DD · demand closed by the user` under "Later messages" and
  set `state: done` in `request.md`.

## 7. Skill proposals

After the demand is closed, call `bezalel:orchestrator` in `skills` mode with
the project root and the templates folder. For each proposal, show the user
its file, why and evidence in 2-3 lines, and ask: approve or decline. Nothing
here blocks the closing.
- Approve (explicit OK): copy the part between the two "SKILL.md" markers,
  exactly, to `.claude/skills/<name>/SKILL.md`, and set `status: approved` and
  `decided_on` in the proposal.
- Decline: `status: declined` and `decided_on`. It is not proposed again.

## 8. Close

Tell the user: `delivery.md`, the knowledge files changed, the open items and
where each one goes, how to run the app, and the skills approved.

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
- Run the evaluator or security when step 1b skipped them, unless the user
  says so or gave `--full`.
