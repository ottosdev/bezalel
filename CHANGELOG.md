# Changelog

Every approved file of the Bezalel plugin, one entry per file, in approval
order. Rules: see "Working rules" in `ROADMAP.md`.

Entry format: `- YYYY-MM-DD · path · what it is`.
No semantic versions until `plugin.json` exists and the plugin loads.

## Phase 0 · Foundation

- 2026-11-26 · `ROADMAP.md` · Source of truth: 12 phases (MVP 0-7), working rules, principles, open decisions.
- 2026-11-26 · `CHANGELOG.md` · This log of approved files.
- 2026-11-26 · `.claude-plugin/plugin.json` · Plugin manifest: name `bezalel`, version 0.1.0, author name only.
- 2026-11-26 · `skills/bezalel-core/SKILL.md` · Core rules: five principles, language, bezalel/ folder contract, verdicts, handoffs, glossary.
- 2026-11-27 · `README.md` · What Bezalel is, current status, principles, where data lives, local test.
- 2026-11-27 · Phase 0 test · Manifest validated; plugin loaded in `finance-test-bezalel` and `bezalel-core` listed.

## Phase 1 · /bezalel:init (new project)

- 2026-11-27 · `templates/context.md` · Template for bezalel/context.md: mode, language block, goal, audience, constraints, layout, sources, open gaps.
- 2026-11-27 · `templates/stack.md` · Template for bezalel/stack.md: layers with reasons, commands, constraints in detail, candidate skills.
- 2026-11-27 · `templates/knowledge-index.md` · Template for bezalel/knowledge/index.md: reading order, module map with approval flag, sources.
- 2026-11-27 · `commands/init.md` · /bezalel:init for new projects: preflight, 7 triage questions, files from templates, approval gate.
- 2026-11-27 · Phase 1 test · Init run in `finance-test-bezalel`: all files, evidence tags, language, gate and CLAUDE.md line OK.
- 2026-11-27 · `commands/init.md` (fix) · Approval citation written in `language.documents`, not hardcoded English.

## Phase 2 · /bezalel:ingest

- 2026-11-27 · `templates/chunk.md` · Template for one chunk: id, module, source, location, kind, summary, tokens; literal body.
- 2026-11-27 · `templates/module-index.md` · Template for modules/<module>/index.md: reading order, module files, chunk catalog, related chunks.
- 2026-11-27 · `commands/ingest.md` · /bezalel:ingest: preflight, keep original, cut plan gate, chunks, indexes, glossary, final check.
- 2026-11-27 · `ROADMAP.md` (rule) · Line limit applies to plugin files only; test material may be longer.
- 2026-11-27 · Test material · `finance-test-bezalel/docs/manual-regras-financeiras.md`: 20-page rules manual for the Phase 2 test (not part of the plugin).
- 2026-11-27 · Phase 2 test · Clean headless ingest: gate, adjust and approval OK; 11 literal chunks, new `goals` module, indexes and glossary verified.
- 2026-11-27 · `ROADMAP.md` (decisions) · Chunk size closed (one topic per chunk, max ~4k, no minimum); small sources closed; source updates moved to Phase 3.
- 2026-11-27 · `README.md` (update) · Status at Phase 2; lists `/bezalel:ingest` and the new templates.

## Phase 3 · Modules

- 2026-11-27 · `templates/prd.md` · Template for modules/<module>/prd.md: goal, users, requirements with ids and evidence, cited rules, dependencies, out of scope, gaps; approval flag.
- 2026-11-27 · `templates/status.md` · Template for modules/<module>/status.md: state, requirement situation with evidence, what exists, decisions, known issues, history.
- 2026-11-27 · Phase 3 test · PRD and status of transactions written from the templates: evidence, chunk ids, gaps and state OK.
- 2026-11-27 · `ROADMAP.md` (test) · Phase 3 test recorded.

## Phase 4 · /bezalel:demand up to the spec

Written in batch mode: the user asked to follow the plan through Phase 4 and review everything at the end. Entries marked (pending final review).

- 2026-11-27 · `templates/request.md` · Template for work/NNNN-slug/request.md: literal request, triage with evidence, risks, later messages, state. (pending final review)
- 2026-11-27 · `templates/spec.md` · Template for work/NNNN-slug/spec.md: scope, cited rules, Given/When/Then criteria, literal messages, screens, answers, open questions; approval fields. (pending final review)
- 2026-11-27 · `agents/orchestrator.md` · Opens a demand: numbering, triage against the knowledge base, request.md, first handoff; never talks to the user directly. (pending final review)
- 2026-11-27 · `agents/analyst.md` · Writes and revises spec.md in draft/revise modes, returns open questions; never approves. (pending final review)
- 2026-11-27 · `commands/demand.md` · /bezalel:demand: preflight, resume by number, orchestrator, analyst, revise loop, spec gate, close. (pending final review)
- 2026-11-27 · Phase 4 test · Demand 0001-register-transaction to an approved spec v3 (35 criteria); assistant played the user. (pending final review)
- 2026-11-27 · `README.md` (update) · Status at Phase 4; lists /bezalel:demand and the new templates. (pending final review)

### Phase 4 review fixes (asked by the user, retested)

- 2026-11-27 · `templates/request.md`, `templates/spec.md` (fix) · New kind `knowledge`; spec section "Knowledge changes". (pending final review)
- 2026-11-27 · `templates/prd.md` (fix) · `approved_on`; approved only at a knowledge demand gate; check every module index before writing a gap. (pending final review)
- 2026-11-27 · `agents/orchestrator.md` (fix) · Knowledge kind; recommends a PRD demand when the main PRD is missing or unapproved; numbering by Glob; never reserves numbers; never fixes the knowledge base itself. (pending final review)
- 2026-11-27 · `agents/analyst.md` (fix) · Knowledge demands draft PRD/status; status requirements synced with the PRD; gap check across modules; no numbers for future demands. (pending final review)
- 2026-11-27 · `commands/demand.md` (fix) · PRD warning handling; the gate of a knowledge demand approves the PRD/status drafts and closes it. (pending final review)
- 2026-11-27 · Phase 4 retest · Demands 0002 (approve transactions PRD) and 0003 (sync status) done; card demand triage got 0003 and the PRD recommendation. (pending final review)
- 2026-11-27 · `templates/decision.md` · Phase 5 file pulled forward: one decision per file, user's quote, proposed/accepted/superseded. (pending final review)
- 2026-11-27 · `agents/analyst.md`, `agents/orchestrator.md`, `commands/demand.md`, `templates/spec.md`, `templates/status.md` (fix) · Knowledge demands draft decisions; the gate accepts them; status links them. (pending final review)
- 2026-11-27 · Decisions test · Demand 0004 recorded and accepted 15 decisions from 0001 and 0002; no protected file changed. (pending final review)
- 2026-11-27 · `commands/demand.md`, `agents/analyst.md`, `agents/orchestrator.md`, `templates/spec.md` (fix) · Knowledge demands close context.md Open gaps, applied only at the gate; user answers saved literally in request.md. (pending final review)
- 2026-11-27 · Context gap test · Demand 0005 closed the recurring-entries gap with decision 0009; only that line changed; answers stored literally. (pending final review)
