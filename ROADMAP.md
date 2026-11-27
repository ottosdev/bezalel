# Bezalel Roadmap

Source of truth for building the Bezalel plugin. Derived once from
`docs/storybook.html` (v0.5, 2026-11-26). From now on, this file wins.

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
- [ ] `agents/architect.md`
- [ ] `templates/plan.md`
- [x] `templates/decision.md` (pulled into Phase 4 fixes; plan-time use still Phase 5)

**Test:** prototype of the transaction screen and a plan split into tasks.

### Phase 6 · Execution (MVP)
Goal: code and tests.
- [ ] `agents/developer.md`
- [ ] `agents/qa.md`
- [ ] `templates/handoff.md`

**Test:** first feature running in `finance-test-bezalel`, with tests.

### Phase 7 · Evals and closing (MVP)
Goal: try to break it, report, update the knowledge base.
- [ ] `agents/evaluator.md`
- [ ] `templates/evals.md`
- [ ] `templates/report.md`
- [ ] `commands/done.md`

**Test:** negative amount and invalid date are caught; `report.md` written;
`status.md` updated. After 3 failed attempts, escalate to the human.

### Phase 8 · Security and review
Goal: two more lenses before closing.
- [ ] `agents/security.md`
- [ ] `agents/reviewer.md`

**Test:** demand 0002 passes through all 8 agents.

### Phase 9 · Existing project (brownfield)
Goal: the "existing project" branch of `/bezalel:init`.
- [ ] `commands/init.md` (existing-project branch)
- [ ] `templates/as-is.md` (adds `modules/<module>/as-is.md`)

**Test:** run `/bezalel:init` again on `finance-test-bezalel`, now as existing.

### Phase 10 · Evolving skills
Goal: propose, approve and use project skills.
- [ ] `templates/skill-proposal.md`
- [ ] `agents/orchestrator.md` (pattern detection)

**Test:** one skill proposed from `finance-test-bezalel`, approved, moved to `.claude/skills/`.

### Phase 11 · Publishing
Goal: anyone can install it. Requires the distribution decision.
- [ ] `.claude-plugin/marketplace.json`
- [ ] `LICENSE`
- [ ] `docs/install.md`

**Test:** install from GitHub on a clean machine and run `/bezalel:init`.

## Open decisions

| Topic | Current direction | Close by |
|---|---|---|
| Distribution (open source or paid) | Undecided | Before Phase 11 |
| Source updates | Sources are never rewritten; how a changed client document flows in is open | Phase 3 |
| Evals scope | Start with the delivery; agent evals later | Phase 7 |

Closed:
- **Chunk size** (Phase 2): one topic per chunk, at most ~4k tokens, no minimum.
- **Small sources** (Phase 2): covered by the chunk rule; a small source becomes few small chunks.

## Postponed (after MVP)

- Self-correction loop (retry limits, what it fixes on its own).
- Search MCP inside the plugin, only if text indexes stop scaling.
- Distribution model (see Open decisions).
