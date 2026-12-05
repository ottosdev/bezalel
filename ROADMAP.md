# Bezalel Roadmap

Source of truth for building the Bezalel plugin. Derived once from
`docs/storybook.html` (v0.5, 2026-11-26; now in `_to_delete/docs/`, replaced by
`docs/guia.html`). From now on, this file wins.

## How to use

- `[ ]` pending · `[x]` approved and logged in `CHANGELOG.md`.
- Phases run in order. A phase starts only after the previous one is
  approved and its test passed in `../finance-test-bezalel`.
- A phase is done when every file is `[x]` and its **Test** passed.
- Phases 0-7 are the MVP.

## Working rules

1. Propose ONE file: path, purpose, approximate size. Wait for OK.
2. Write only that file, max ~150 lines, and show it in full.
   The line limit applies to plugin files only. Test material in
   `finance-test-bezalel` may be longer, with the user's OK.
3. Wait for review: approve, adjust or discard.
4. Log the approved file in `CHANGELOG.md`, tick it here, then move on.
5. Never create several files at once. Never skip a phase.
6. Never document a command, file or script that does not exist yet.

## Principles (every agent, every command)

- **Evidence:** every claim is `confirmed`, `inferred` or `gap`. Gaps become questions.
- **Gates:** spec, prototype and plan advance only with human approval.
- **Minimal context:** read index → module → chunk. Short handoffs (300-500 tokens).
- **Knowledge stays current:** `/bezalel:done` closes only after `status.md` and decisions are updated.
- **Skills are proposed, never imposed.**
- **Verdicts:** `approved`, `warning`, `blocked`.

## Phases

### Phase 0 · Foundation (MVP)
Goal: the plugin exists, installs and says what it is.
- [x] `ROADMAP.md`
- [x] `CHANGELOG.md`
- [x] `.claude-plugin/plugin.json`
- [x] `skills/bezalel-core/SKILL.md` (principles + glossary)
- [x] `README.md` (last: describes only what exists)

**Test:** install the empty plugin in `finance-test-bezalel` and see it load.
Passed 2026-11-27: `claude plugin validate` OK; `bezalel-core` listed with `--plugin-dir`.

### Phase 1 · `/bezalel:init` for a new project (MVP)
Goal: triage. Language, goal, stack and initial modules.
- [x] `commands/init.md`
- [x] `templates/context.md`
- [x] `templates/stack.md`
- [x] `templates/knowledge-index.md`

**Test:** run on the empty `finance-test-bezalel`. It produces `bezalel/context.md`,
`bezalel/stack.md` and the modules accounts, transactions, categories and reports.
`CLAUDE.md` gets one line pointing to `bezalel/context.md`.
Passed 2026-11-27. Modules followed the user's answers instead: auth,
transactions, categories, credit-cards, dashboard. Expected: the init maps
what the user describes, not a fixed list.

### Phase 2 · `/bezalel:ingest` (MVP)
Goal: a large document becomes chunks with an index.
- [x] `commands/ingest.md`
- [x] `templates/chunk.md`
- [x] `templates/module-index.md`

**Test:** write a ~20-page manual of financial rules and ingest it. Calibrate
the chunk size (start at 2-4k tokens, split by topic first).
Passed 2026-11-27 (clean run, headless): gate stopped before any chunk,
"adjust" showed the plan again, approval wrote 11 literal chunks in 5 modules
plus the new `goals` module, indexes and glossary. All chunks came out under
2k tokens: topic-first beats the 2-4k target on small sources.

### Phase 3 · Modules (MVP)
Goal: what each module should be, and what it is now.
- [x] `templates/prd.md`
- [x] `templates/status.md`

**Test:** PRD and status of the transactions module, citing chunk ids.
Passed 2026-11-27 (headless, no command yet): 17 requirements with evidence,
rules cited by id, `chunks` matches the body, 9 gaps as questions, status
`not-started` matching the index. Model slips, not template issues: two table
rows on one line; one gap asked about a section that lives in credit-cards.

### Phase 4 · `/bezalel:demand` up to the spec (MVP)
Goal: a request becomes a spec, with questions and a gate.
- [x] `commands/demand.md`
- [x] `agents/orchestrator.md`
- [x] `agents/analyst.md`
- [x] `templates/request.md`
- [x] `templates/spec.md`

**Test:** demand `0001-add-transaction` up to an approved spec.
Passed 2026-11-27 (headless; the assistant played the user, answers recorded
in `request.md` and `spec.md`). The orchestrator named it
`0001-register-transaction`, asked 4 triage questions and proposed splitting
card installments into 0002. The analyst asked 7 questions plus 1 more in
revise; spec went v1 → v3 with 35 acceptance criteria, all tagged, messages
literal. It waited for an explicit "aprovado" before `approved: true`. The
knowledge base was not touched.
Review fixes 2026-11-27: new demand kind `knowledge` (write, fix or approve a
PRD or status, approved at the same gate; chunks, sources and the knowledge
index never change); PRD approval goes through it; gaps checked against every
module index first; demand numbers found by Glob and never reserved; status
requirements kept in sync with the PRD. Retested: 0002 fixed and approved the
transactions PRD (19 requirements, 6.2 gap gone); triage of a card demand got
0003 and recommended a credit-cards PRD first; 0003 synced status with the PRD.
Decisions (pulled forward from Phase 5, asked by the user): knowledge demands
record decisions in `bezalel/decisions/`, proposed until the gate. Tested:
0004 recorded 15 decisions from 0001 and 0002, each quoting the user.
Context gaps: a knowledge demand can close an Open gap of `context.md`; the
change is written in the spec and applied only at the gate (never `language`
or `mode`). User answers are kept literally in `request.md`. Tested: 0005
closed the recurring-entries gap citing decision 0009; one line changed.

### Phase 5 · Prototype and plan (MVP)
Goal: validated screen (after spec, before plan) and approved plan.
- [x] `agents/architect.md`
- [x] `templates/plan.md`
- [x] `templates/decision.md` (pulled into Phase 4 fixes; plan-time use still Phase 5)

**Test:** prototype of the transaction screen and a plan split into tasks.
Passed 2026-11-27 (headless; the assistant played the user, and its answers
are marked as test in `request.md`). Demand 0001: the architect drew 5
screens in `prototype/index.html` with the spec's messages literal and
everything else marked `suggestion`, and asked 5 questions. Plan mode wrote
`plan.md` with 14 tasks (11 developer, 3 qa), all 35 ACs covered by a build
task and a test task (checked by grep), 2 decisions proposed and 8 questions.
Fixes from the tests: prototype lives in `prototype/`; labels outside the
spec are `suggestion`; a state the spec does not name becomes a question;
empty projects ask for the code folder; decision quotes stay pending until
the plan gate. `/bezalel:demand` now runs prototype (step 6) and plan
(step 7), each with its gate. Not tested: the prototype in a browser, and a
real run of the command with a user.

### Phase 6 · Execution (MVP)
Goal: code and tests.
- [x] `agents/developer.md`
- [x] `agents/qa.md`
- [x] `templates/handoff.md`

**Test:** first feature running in `finance-test-bezalel`, with tests.
Passed 2026-11-27 (headless; the assistant played the user, answers marked
as test in `request.md`). Demand 0001 redone from the approved spec: the
architect drew 6 screens (9 questions), then plan v2 with 23 tasks (11
developer, 12 qa), 35 ACs plus 8 prototype behaviours (PB) and 1 plan rule
(PL-01) covered, decisions 0016-0018 accepted at the gate. Step 8 ran 16
rounds, alternating developer and qa, tracked only by `tasks_done` in the
handoffs 09-26. Result: Next.js app in the repo root, Postgres in Docker,
133 Vitest and 73 Playwright tests passing (Playwright stable in 3 runs),
build OK, `state: evals`. Rechecked outside the flow: typecheck clean,
133/133. Agents asked 7 questions during the build (category order, DB
driver, Next 16 writing `AGENTS.md`, a dev server the user was running,
tab title, shadcn/ui packages). Fixes from the test: the developer installed
a driver and the shadcn/ui packages before asking, so packages are now asked
before installing; neither agent may stop a process it did not start.

### Phase 7 · Evals and closing (MVP)
Goal: try to break it, report, update the knowledge base.
- [x] `agents/evaluator.md`
- [x] `templates/evals.md`
- [x] `templates/report.md` (renamed `templates/delivery.md` in Phase 8: subagents may not write files named "report")
- [x] `commands/done.md`

**Test:** negative amount and invalid date are caught; `report.md` written;
`status.md` updated. After 3 failed attempts, escalate to the human.
Passed 2026-11-28 (headless, the assistant played the user). `/bezalel:done
0001`: 32 eval cases from VL-01..12, RL-01..12, the ACs and PL-01, proven on
the server (the Server Action called by HTTP) and on the screen (Playwright).
Round 1: 31 caught, including negative amounts and impossible dates; EV-32
escaped (two equal submissions at the same instant both saved, RL-12).
Developer fix in one transaction with an advisory lock, qa added 4 parallel
tests, round 2: 32/32. Two questions accepted by the user. Report approved
at the gate: transactions and categories `in-progress`, stack.md commands
filled, `state: done`. The 3-round escalation is written in `done.md` but was
not reached: the fix worked in round 2. Fix from the test: Claude Code tells
subagents not to write "report" files, so the evaluator now says its files
are demand files read from disk.

### Phase 8 · Security and review
Goal: two more lenses before closing.
- [x] `agents/security.md`
- [x] `agents/reviewer.md`

**Test:** demand 0002 passes through all 8 agents.
Passed 2026-11-28 (headless, the assistant played the user). The number 0002
was taken by a knowledge demand, so the test demand is
0006-filter-person-view (TRA-R10, Otto/Luana/Casal view of the month list).
`/bezalel:demand`: orchestrator, analyst (spec v2, 15 ACs), architect
(prototype, plan v2 with 8 tasks, decision 0019), developer and qa (263 tests,
0 fix rounds, 1 question). `/bezalel:done 0006`: evaluator 27/27 caught;
security no finding, 2 older risks listed apart (esbuild advisory, `pnpm dev`
open to the LAN), one sent to a new demand; reviewer `blocked` on a real
defect (delivery.md listed changes the closing cannot apply) plus 4 should
findings (tests pinned to November 2026, a duplicated URL rule, an unused
function, a missing known issue). All fixed by developer, qa and evaluator;
review round 2 approved with 268 tests. Closing gate passed, TRA-R10 `done`.
Fix from the test: Claude Code blocks subagents from writing files named
like reports, so `report.md` became `delivery.md`.

### Phase 9 · Existing project (brownfield)
Goal: the "existing project" branch of `/bezalel:init`.
- [x] `commands/init.md` (existing-project branch)
- [x] `templates/as-is.md` (adds `modules/<module>/as-is.md`)

**Test:** run `/bezalel:init` again on `finance-test-bezalel`, now as existing.
Passed 2026-11-28 (headless, the assistant played the user). `/bezalel:init`
can only start where `bezalel/` does not exist, so it ran on a copy of the
`finance-test-bezalel` code without `bezalel/`, `CLAUDE.md`, `.env` and
`.git`. It saw the code, asked new or existing, read the manifests, schema,
routes and tests without running anything, then asked only what the code
does not say. Stack `[confirmed]` from `package.json` and
`docker-compose.yml`, hosting `[gap]`, 6 modules (2 `in-progress` with code),
`as-is.md`, `status.md` and `index.md` for transactions and categories with
file and line on every item, 7 doubts as questions, gate, `mode: existing`.
No code file changed.

### Phase 10 · Evolving skills
Goal: propose, approve and use project skills.
- [x] `templates/skill-proposal.md`
- [x] `agents/orchestrator.md` (pattern detection)

**Test:** one skill proposed from `finance-test-bezalel`, approved, moved to `.claude/skills/`.
Passed 2026-11-28 (headless, the assistant played the user), in step 7 of
`/bezalel:done 0006`, with 0001 and 0006 closed. The orchestrator in
`skills` mode proposed 2 skills from patterns seen in both demands:
`e2e-isolated-runs` (build in `.next-e2e`, own port and test database, never
touch the user's `next dev`, clock-safe flows; evidence handoffs 10-qa of
0001, T-01 and R1 of 0006) and `layered-feature-slice` (the same task order
in both plans). The first was approved and copied, exactly, to
`.claude/skills/e2e-isolated-runs/SKILL.md` (26 lines); the second was
declined. Both proposals carry `status` and `decided_on`. The approval step
lives in `commands/done.md`, not in a new file.

### Phase 11 · Publishing
Goal: anyone can install it. Requires the distribution decision.
- [x] `.claude-plugin/marketplace.json`
- [x] `LICENSE`
- [x] `docs/install.md` (written, then moved at the user's request into the playbook, section "Instalar", `docs/playbook.html#instalar`)

**Test:** install from GitHub on a clean machine and run `/bezalel:init`.
Partly done 2026-11-28. Distribution decided by the user: open source, MIT.
`claude plugin validate .` passed (plugin and marketplace). In a clean
Claude Code config (`CLAUDE_CONFIG_DIR` pointing to an empty folder), from a
local copy of the repository: `claude plugin marketplace add` and
`claude plugin install bezalel@bezalel` worked, and `claude plugin details`
listed 4 commands, 8 agents and the core skill (~1k tokens always on).
Running `/bezalel:init` there stopped at "Not logged in": a clean config has
no login, and copying credentials was not done. Still to do, after the
user's review and push: install from `ottosdev/bezalel` on GitHub and run
`/bezalel:init` with a logged-in clean setup.

## Open decisions

| Topic | Current direction | Close by |
|---|---|---|
| Source updates | Sources are never rewritten; how a changed client document flows in is open | Phase 3 |

Closed:
- **Distribution** (Phase 11): open source, MIT license, installed from the `ottosdev/bezalel` repository, which is also its own marketplace.
- **Evals scope** (Phase 7): the delivery only, attacked on the server and on the screen; evals of the agents themselves come after the MVP.
- **Chunk size** (Phase 2): one topic per chunk, at most ~4k tokens, no minimum.
- **Small sources** (Phase 2): covered by the chunk rule; a small source becomes few small chunks.

## Postponed (after MVP)

- Evals of the agents themselves (is the spec complete, does the plan cover it).
- Search MCP inside the plugin, only if text indexes stop scaling.
- **Knowledge depth levels per module.** Each module index carries a
  `depth` field, and each level has a checkable criterion:
  0 map (the module exists, its job and borders), 1 surface (structure,
  entry points, routes, screens: today's `as-is.md`), 2 behavior (business
  rules, data flow, contracts, integrations, each with evidence),
  3 deep (edge cases, implicit rules, tech debt, `inferred` turned into
  `confirmed`). Deepen on demand: a demand raises only the modules it
  touches, before the spec; a manual command (e.g. `/bezalel:deepen
  <module> [level]`) may come later. A level expires when the module's code
  changed after the last read. Open question: may level 3 run code or
  tests? Today `/bezalel:init` never runs the code.
- **Model and effort per agent.** Add `model` and `effort` to each agent's
  frontmatter, using aliases (`opus`, `sonnet`), never fixed model IDs.
  Rules: who thinks first is worth more (an error in the spec spreads to
  plan, code and tests), and who checks is not the model that wrote.
  Proposal: `orchestrator` sonnet/medium, `analyst` opus/high, `architect`
  opus/medium, `developer` sonnet/high, `qa` sonnet/medium, `evaluator`,
  `security` and `reviewer` opus/medium. No agent on haiku today.
  **Test:** run the same demand in `finance-test-bezalel` with sonnet in
  `evaluator` and `reviewer`; keep opus only where it finds more. The
  playbook explains how a user without Opus overrides it or uses `inherit`.
