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

## Phase 5 · Prototype and plan

- 2026-11-27 · `agents/architect.md` · Prototype mode (prototype/index.html per spec screens, literal messages) and plan mode (plan.md in tasks tied to ACs, decision drafts); never approves, never writes product code.
- 2026-11-27 · `templates/plan.md` · Template for work/NNNN-slug/plan.md: approach, tasks tied to ACs, AC coverage matrix, prototype, risks, decisions, knowledge to update; prototype and plan approval fields. (pending final review)
- 2026-11-27 · `commands/demand.md` (update) · Steps 6 (prototype) and 7 (plan) with gates; state moves prototype, plan, build. (pending final review)
- 2026-11-27 · `agents/architect.md` (fix) · Prototype in prototype/index.html; labels outside the spec marked suggestion; unnamed states become questions; asks for the code folder in an empty project; decision quotes pending until the plan gate. (pending final review)
- 2026-11-27 · Phase 5 test · Demand 0001: prototype of 5 screens, then plan with 14 tasks and all 35 ACs covered; 2 decisions proposed. Assistant played the user. (pending final review)
- 2026-11-27 · `README.md`, `ROADMAP.md` (update) · Status at Phase 5; test recorded. (pending final review)
- 2026-11-27 · Phase 5 review · `commands/demand.md` (plan gate fills the quote and date of accepted decisions; Never list allows the plan's decisions; trimmed), `agents/architect.md` (revise in prototype mode has no version). (pending final review)
- 2026-11-27 · Phase 5 cleanup · Test material of demand 0001 removed from finance-test-bezalel (plan.md, prototype/, handoffs 05-06, decisions 0016-0017); request.md back to state spec. The results stay recorded in ROADMAP.md.

## Phase 6 · Execution

Written in batch mode: the user asked to finish Phase 6 in one go. Entries marked (pending final review).

- 2026-11-27 · `templates/handoff.md` · Template for work/NNNN-slug/handoffs/NN-<agent>.md: from/to, mode, tasks_done/tasks_open as the build record, files changed, checks run, qa failures with cause, questions, verdict. (pending final review)
- 2026-11-27 · `agents/developer.md` · Build and fix modes: only the plan's files, literal spec texts, packages from stack.md, no secrets, fills `[gap]` commands in stack.md, runs checks; never writes qa's tests or changes spec/plan. (pending final review)
- 2026-11-27 · `agents/qa.md` · Test and final modes: tests named with AC ids, spec as oracle, whole suite and build, failures classified code/test/spec, coverage by grep; never changes product code or weakens a test. (pending final review)
- 2026-11-27 · `commands/demand.md` (update) · Step 8 Build: rounds of developer/qa from the plan order, progress from handoffs, fix loop with 3-round limit, qa final, `state: evals`; step 9 Close. (pending final review)
- 2026-11-27 · `agents/developer.md`, `agents/qa.md` (fix) · Packages outside stack.md asked before installing; never stop a process the agent did not start. (pending final review)
- 2026-11-27 · Phase 6 test · Demand 0001: prototype (6 screens), plan v2 (23 tasks), build in 16 developer/qa rounds; 133 Vitest + 73 Playwright passing, 35/35 ACs covered, `state: evals`. Assistant played the user. (pending final review)
- 2026-11-27 · `README.md`, `ROADMAP.md` (update) · Status at Phase 6; test recorded. (pending final review)
- 2026-11-27 · `docs/storybook.html` (v0.6) · Floating side menu with chapter descriptions, reading progress and current chapter; new "Como usar" section (4 commands, gate words) with a demo mode replaying the real finance-test run; "what exists today" and phase status updated. (pending final review)

## Phase 7 · Evals and closing

- 2026-11-28 · `templates/evals.md` · Template for work/NNNN-slug/evals.md: attack cases tied to rules and ACs, literal expected text, caught/escaped, causes, up to 3 rounds then the user decides.
- 2026-11-28 · `agents/evaluator.md` · Evaluator (pending final review): `eval` mode attacks every rule, limit and AC on the server and on the screen, probes in `work/NNNN/evals/`, caught/escaped with cause; `report` mode updates evals.md, writes report.md with exact knowledge changes.
- 2026-11-28 · `templates/report.md` · Template for work/NNNN-slug/report.md (pending final review): in short, delivered requirements, tests, evals, security, decisions, how to run, open items, exact knowledge changes, closing approval.
- 2026-11-28 · `commands/done.md` · /bezalel:done (pending final review): preflight on `state: evals`, eval rounds with fixes by developer and qa, 3-round limit then the user decides, report, closing gate that applies the knowledge changes and sets `state: done`.
- 2026-11-28 · `agents/developer.md`, `agents/qa.md`, `commands/demand.md` (update) · Fix mode and test mode take an evaluator handoff in `state: evals`; demand step 9 points to `/bezalel:done`.
- 2026-11-28 · `agents/evaluator.md` (fix) · Claude Code tells subagents not to write report files, so the evaluator returned report.md as text: it now says its files are demand files read from disk. It also brings evals.md up to date (answers, verdict) before the report.
- 2026-11-28 · Phase 7 test · `/bezalel:done 0001` in `finance-test-bezalel`: round 1, 32 cases, 31 caught (negative amounts EV-03, impossible dates EV-12 and EV-13 among them), EV-32 escaped (two equal submissions at the same instant both saved). Developer fix (one transaction with an advisory lock), qa added 4 parallel tests (137 Vitest), round 2: 32/32 caught. Report approved at the gate; transactions and categories `in-progress`, stack.md commands filled, `state: done`. The 3-round escalation was not reached.

## Phase 8 · Security and review

- 2026-11-28 · `agents/security.md` · Security (pending final review): scope is what the demand changed; secrets, package audit and unasked packages, injection, raw HTML, server-side validation, access, personal data, errors; high/medium/low, high blocks; older problems are risks, not findings; never prints a secret.
- 2026-11-28 · `agents/reviewer.md` · Reviewer (pending final review): spec end to end on at least 5 ACs, scope, plan decisions, literal texts, honest tests, readable code, checks rerun, delivery.md against the evidence and the plan's knowledge updates; must/should with cause code, test, delivery or spec.
- 2026-11-28 · `commands/done.md`, `agents/developer.md`, `agents/qa.md` (update) · done gains step 3 Security and step 5 Review, each with fix rounds (3 at most, then the user); developer fix mode and qa test mode take security and reviewer handoffs; report.md gains a security line.
- 2026-11-28 · `templates/report.md` → `templates/delivery.md` (rename) · Claude Code blocks subagents from writing files named like reports ("Subagents should return findings as text, not write report files"), whatever the prompt says. The demand file is now `delivery.md` and the evaluator mode `delivery`; core skill, context template, init, orchestrator, reviewer and done updated. The two report.md files of the test project were renamed.
- 2026-11-28 · Phase 8 test · Demand 0006-filter-person-view through all 8 agents: spec v2 (15 ACs), prototype, plan v2 (8 tasks, decision 0019), build with 263 tests; done: evaluator 27/27, security no finding (2 older risks), reviewer blocked on delivery.md listing changes the closing cannot apply plus 4 should findings, all fixed; review round 2 approved, 268 tests, closing gate passed.

## Phase 9 · Existing project (brownfield)

- 2026-11-28 · `templates/as-is.md` · Template for modules/<module>/as-is.md (pending final review): what the existing code does - screens, actions, data, rules found in the code, tests, dependencies, doubts - each line with file and line.
- 2026-11-28 · `commands/init.md` (existing-project branch) · (pending final review) Step 1E reads manifests, README, tree, routes, schema, actions and tests without running them; questions show what was found first; writes `mode: existing`, modules `in-progress` where code exists, and as-is.md, status.md, index.md per module with code. Grep added to the tools. Core skill lists as-is.md and `work/NNNN/evals/`.
- 2026-11-28 · Phase 9 test · `/bezalel:init` on a copy of the finance-test-bezalel code without `bezalel/`: existing detected, stack confirmed from the manifests, 6 modules, as-is and status for transactions and categories, gate passed, no code changed.

## Phase 10 · Evolving skills

- 2026-11-28 · `templates/skill-proposal.md` · Template for bezalel/skills-proposed/<name>.md (pending final review): needs the pattern in 2 closed demands; why, evidence, who uses it, overlaps; the skill itself between two markers, in English, at most ~80 lines, citing project files.
- 2026-11-28 · `agents/orchestrator.md` (pattern detection) · (pending final review) New `skills` mode: reads closed demands (plans, handoffs, delivery.md), existing skills and proposals; writes at most 2 proposals; never writes in `.claude/skills/`.
- 2026-11-28 · `commands/done.md` (update) · (pending final review) Step 7 calls the orchestrator in `skills` mode after closing; approve copies the skill exactly to `.claude/skills/<name>/SKILL.md`, decline marks it and never proposes it again.
- 2026-11-28 · Phase 10 test · In `/bezalel:done 0006`: 2 proposals from 0001 and 0006; `e2e-isolated-runs` approved and copied to `.claude/skills/`, `layered-feature-slice` declined.
- 2026-11-28 · `README.md` (update) · Status Phase 10 of 11; init existing path, `/bezalel:done`, evaluator, security, reviewer, skills; playbook link.

## Docs after Phase 10

- 2026-11-28 · `docs/storybook.html` (v0.7) · Phases 0-10 ready; "Como usar" with 5 commands (adds `/bezalel:done`) and a playbook link; demo extended to 18 steps (evals, fix round, security and review, closing gate, skill); simulation fixed (the architect draws the prototype; evaluator before security and reviewer); agents, evals, delivery, skills and existing-project triage rewritten from the real runs; report.md → delivery.md.
- 2026-11-28 · `docs/playbook.html` · Day-to-day guide in pt-BR, as a page (first written as playbook.md, converted at the user's request), with a scenario picker and a closing checklist: the 5 commands, 8 scenarios (new, existing, document, feature, bug, knowledge, closing, resume), how to answer gates, verdicts and causes, what to do when something goes off track, good practices, where to look, closing checklist.
- 2026-11-28 · `docs/storybook/` (v0.8) · One page at a time instead of one long page, at the user's request: 14 pages kept in a single file, `docs/storybook/index.html`, where the menu, the cards and the address (`#conceitos`, `#sdd`) choose the page shown, so navigation works in any viewer, including the app's preview pane (separate files gave "not found" there). The pages are (home with the map, how to use with the demo, concepts, simulation, principles and language, the 7 flow chapters, plugin and folders, plan and decisions) CSS and JS inlined, side menu of pages, previous/next links. New page "Conceitos": SDD, SDLC, a table of the SDLC inside Bezalel, 17 pieces of Bezalel with the theory behind each one, and a study path. Decisions table updated (evals, chunk, self-correction closed). `docs/storybook.html` now redirects.
- 2026-11-28 · Final review of Phases 4-10 · Handoff template knows all 8 agents and every mode; failures section covers qa, evaluator, security and reviewer. Analyst, architect and orchestrator write handoffs from the template. Architect drafts a decision for each user answer that sets behavior the PRD does not have (the gap the 0006 reviewer found). Core glossary gains delivery and as-is. `commands/demand.md` compacted from 172 to 154 lines.

## Phase 11 · Publishing

- 2026-11-28 · `LICENSE` · MIT, copyright 2026 Otto, chosen by the user. (pending final review)
- 2026-11-28 · `.claude-plugin/marketplace.json` · The repository is its own marketplace `bezalel`, one plugin with source `./`, version 0.1.0, MIT. `plugin.json` gains `repository` and `license`. `.gitignore` ignores `.DS_Store` (the validator flags it). (pending final review)
- 2026-11-28 · `docs/install.md` · Install guide in pt-BR: requirements, one-step and two-step install, terminal commands, user or project scope, check, first use, update, uninstall, local copy with `--plugin-dir`, common problems, how to publish a version. Linked from README, storybook and playbook. (pending final review)
- 2026-11-28 · Phase 11 test (partial) · `claude plugin validate .` passed; install from a local copy into a clean config worked (4 commands, 8 agents, core skill). Running a command there needs a login. The GitHub install waits for the user's review and push.
- 2026-11-28 · `docs/storybook/index.html` (install page) · At the user's request, the install guide left `docs/install.md` and became the storybook page "Instalação" (requirements, one-step install, older versions, terminal, team scope, local copy, check and first use, update, uninstall, common problems, publishing a version). The storybook pages now live in one file and switch without changing files, so the menu and the cards work in the app's preview pane too. README and playbook link to it.
- 2026-11-28 · `docs/playbook.html`, `docs/storybook/index.html` (split by purpose) · At the user's request, following the definitions they gave: the playbook is for doing and the storybook is for telling and explaining. The playbook gains "Instalar" (requirements, install, check, other ways, update, uninstall), "Primeiros passos" (init, ingest, demand, done), install problems in "Quando sai do trilho" and "Publicar uma versão". The storybook loses the install page and the how-to part of "Como usar"; the demo becomes its own page "Demonstração"; the home page and the menu send "doing" to the playbook.
- 2026-11-30 · `agents/*.md` (model tiering) · At the user's request, to cut token use: `model:` added to the 8 agents; analyst and architect `opus`, orchestrator, developer, qa, evaluator, security and reviewer `sonnet` (before, all inherited the session model). Version 0.1.1 in `plugin.json` and `marketplace.json`.

## Slim · Cost adjustments (branch `slim`)

- 2026-12-04 · `agents/analyst.md`, `agents/architect.md` (model) · `model: sonnet` by default; `opus` only when the demand is `--deep`.
- 2026-12-04 · `commands/demand.md` (flags) · `--quick` (no prototype; plan gate, decisions and `status.md` update stay) and `--deep` (analyst and architect on opus, passed per call); both kept in `request.md`; a warning when a quick demand is sensitive.
- 2026-12-04 · `agents/architect.md`, `templates/plan.md` (quick) · No prototype mode and no prototype approval needed in a quick demand; `prototype: none`.
- 2026-12-04 · `agents/orchestrator.md`, `templates/request.md` (triage) · Frontmatter `quick`, `deep`, `sensitive` and a "Sensitive" triage line (data, money, authentication or access).
- 2026-12-04 · `commands/done.md` (lean closing) · Evaluator and security run only when sensitive or with `--full`, never for quick without `--full`; review is 1 round, up to 3 with `--rounds`; flags in the argument hint.
- 2026-12-04 · `agents/evaluator.md`, `agents/reviewer.md`, `templates/delivery.md` (checks skipped) · `delivery` mode accepts `checks: skipped` (no probes; Evals and Security lines `not run`); the reviewer flags a skipped check on a sensitive change.
- 2026-12-04 · `README.md`, `docs/playbook.html` (update) · Flags and the new closing rules; the playbook says the new modes are not tested in a real project yet.
- 2026-12-04 · `skills/bezalel-core/SKILL.md` (shorter) · Glossary removed (kept in `_to_delete/core-glossary.md`), contract and principles tightened, new "Agent contract" shared by the 8 agents; description cut to one sentence.
- 2026-12-04 · `agents/*.md` (shorter) · Repeated blocks (never talk to the user, input, handoff and return, common "Never" lines, "mention commands that do not exist") now live in the core contract; descriptions cut to one line.
- 2026-12-04 · `references/` · `knowledge-demand.md` (analyst), `knowledge-gate.md` (demand step 5) and `skills-mode.md` (orchestrator), moved verbatim out of the agents and the command; read only in those modes.
- 2026-12-04 · `commands/demand.md`, `commands/done.md`, `commands/init.md`, `commands/ingest.md` (shorter) · Gate wording, records and fix routing stated once; `/bezalel:ingest` and `templates/chunk.md` now say "one topic, at most ~4k tokens, no minimum", as decided in the ROADMAP.
- 2026-12-04 · `templates/*.md` (comments) · Language and frontmatter rules that the core already states removed; header comments of spec, prd, plan and evals cut to what only the template says.
- 2026-12-04 · Slim evals · `.claude/evals/`: 313 static obligations and 12 model scenarios, 313/313 and 12/12 before and after the cuts.
- 2026-12-04 · `sensitive` (definition) · After the `--quick` test on `finance-test-bezalel`, "sensitive" means writes, changes or deletes data or money, changes authentication or access, or exposes data in a new place; only reading on an existing screen or changing layout and text is not. Same wording in the orchestrator, `demand.md`, `done.md`, the reviewer, `templates/request.md`, README and playbook.
- 2026-12-04 · `docs/guia.html` · One guide in pt-BR replaces the playbook and the storybook: a single static page with the demand track (common, sensitive, `--quick`), install, the four commands and their flags, the 8 agents, the `bezalel/` folder, the five rules, situations, the origin of the name, inspirations (Spec Kit, Kiro, BMAD) and the theory behind each piece. The old files moved to `_to_delete/docs/`.
- 2026-12-04 · `README.md`, `ROADMAP.md` (links) · Point to `docs/guia.html`.
- 2026-12-04 · `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` (version) · 0.1.1 to 0.2.0 for the slim work (flags, lean closing, shorter texts, `references/`, one guide), so `claude plugin update` sees it.
