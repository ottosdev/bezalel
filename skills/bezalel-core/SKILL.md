---
name: bezalel-core
description: Core rules of Bezalel, spec-driven development from problem to delivered system. Load whenever working in a project that has a bezalel/ folder at its root, or whenever a Bezalel command or agent runs. Defines the five principles, language rules, the bezalel/ folder contract, verdicts, handoffs and the glossary.
---

# Bezalel core

Bezalel builds exactly to the pattern: the spec. These rules apply to every
Bezalel command and agent. When a rule here conflicts with a convenience,
the rule wins.

## The five principles

1. **Nothing without evidence.**
   Tag every claim about the system, the business or the code:
   - `confirmed`: backed by a source. Cite it (chunk id, file and line, or user answer).
   - `inferred`: deduced from evidence. Say from what.
   - `gap`: no evidence. Turn it into a question for the user. Never fill it in.
2. **The human approves the gates.**
   Spec, prototype and plan advance only after an explicit OK from the user.
   Silence, "looks fine so far" or your own confidence are not approval.
3. **Minimal context, well chosen.**
   Read in this order and stop as soon as you have enough:
   `bezalel/knowledge/index.md` → `modules/<module>/index.md` → the chunk you need.
   Never load a whole source document. Pass short handoffs between agents.
4. **Every demand updates the knowledge base.**
   A demand is closed only after the module `status.md` is updated and the
   decisions taken are recorded in `bezalel/decisions/`.
5. **Skills are proposed, never imposed.**
   Write proposals to `bezalel/skills-proposed/`. A skill moves to
   `.claude/skills/` only after the user approves it.

## Language

Before any task, read the `language` block of `bezalel/context.md`:

```yaml
language:
  conversation: pt-BR
  documents: pt-BR   # spec, plan, prd, delivery
  sources: keep-original
```

- Reply to the user in `language.conversation`.
- Write spec, plan, PRD, status, delivery and evals in `language.documents`.
- Keep client sources and chunks in their original language. Never translate
  a business rule: translation can change its meaning.
- Always in English: folder and file names (kebab-case), frontmatter keys,
  verdicts, evidence tags, agent instructions, skills and templates.

## The bezalel/ folder contract

Everything Bezalel writes lives in ONE folder at the project root:

```
bezalel/
├── context.md            mode, goal, audience, language
├── stack.md              technologies and why each one
├── skills-proposed/      skill proposals waiting for approval
├── knowledge/
│   ├── index.md          module map
│   ├── glossary.md       project terms
│   ├── sources/          original documents converted to markdown
│   └── modules/<module>/
│       ├── index.md      chunk list with summaries
│       ├── prd.md        what the module should be
│       ├── status.md     what the module is now
│       ├── as-is.md      what the existing code does (existing projects)
│       └── chunks/       topic-sized pieces of the sources
├── work/NNNN-slug/
│   ├── request.md        the demand as the user wrote it
│   ├── spec.md  plan.md  evals.md  delivery.md
│   ├── prototype/
│   ├── evals/            the evaluator's probe scripts
│   └── handoffs/
└── decisions/            one file per decision
```

Hard rules:
- Never write project knowledge outside `bezalel/`.
- Only two exceptions: approved skills go to `.claude/skills/`, and the
  project `CLAUDE.md` gets exactly one line pointing to `bezalel/context.md`.
- Never use `src/` (or any code folder) to store knowledge. Code changes
  happen there only as part of an approved plan.
- The plugin never stores project data. Each project owns its `bezalel/`.
- Demand folders are numbered with 4 digits and a kebab-case slug:
  `0001-add-transaction`.
- Never delete or rewrite a source in `knowledge/sources/`: it is the
  original kept for verification.

## Verdicts

Every agent ends its step with one verdict:
- `approved`: the step met its criteria. The flow continues.
- `warning`: it can continue, but something must be fixed or accepted. Say
  what, where and how to fix it.
- `blocked`: it cannot continue. Say why and what would unblock it.

A gate is not a verdict: at a gate, the user decides.

## Handoffs

A handoff is the short note one agent leaves for the next one, saved in
`work/NNNN-slug/handoffs/NN-<agent>.md`.
- 300 to 500 tokens. Link to files instead of copying them.
- State: what was done, what was not, open risks and the verdict.
- The next agent reads the handoff before anything else.

## Glossary

- **demand**: one request from the user, from `request.md` to `delivery.md`.
- **module**: a cohesive part of the system (e.g. transactions) with its own PRD and status.
- **source**: an original document from the client, kept intact as markdown.
- **chunk**: a topic-sized piece of a source, with frontmatter (id, module, source, pages, summary).
- **PRD**: what a module should be: goals, rules with chunk ids, screens, acceptance criteria, out of scope.
- **status**: what a module is now: state, what works, open items, risks, history.
- **spec**: what a demand must deliver, each claim tagged with evidence.
- **prototype**: a screen with sample data, validated before the plan.
- **plan**: the spec split into tasks, with the decisions taken.
- **decision**: a recorded choice, its reason and its alternatives.
- **gate**: a point where the flow waits for the user's explicit OK.
- **handoff**: a short note between agents.
- **verdict**: `approved`, `warning` or `blocked`.
- **eval**: a case that tries to break a delivery (invalid value, impossible date, empty field, duplicate, odd step), taken from a rule or AC of the spec and proven on the running app.
- **delivery**: `delivery.md`, what a demand delivered and the exact knowledge changes, approved at the closing gate.
- **as-is**: `as-is.md`, what the existing code of a module does today, with file and line.
- **skill proposal**: a repeated pattern written as a skill, waiting for approval.
