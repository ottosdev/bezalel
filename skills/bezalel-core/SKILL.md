---
name: bezalel-core
description: Core rules of Bezalel spec-driven development. Use when working in a project with a bezalel/ folder, or when a Bezalel command or agent runs.
---

# Bezalel core

Bezalel builds exactly to the pattern: the spec. These rules apply to every
command and agent. When a rule conflicts with a convenience, the rule wins.

## The five principles

1. **Nothing without evidence.** Tag every claim about the system, the
   business or the code:
   - `confirmed`: backed by a source. Cite it (chunk id, file and line, or user answer).
   - `inferred`: deduced from evidence. Say from what.
   - `gap`: no evidence. Turn it into a question for the user. Never fill it in.
2. **The human approves the gates.** Spec, prototype and plan advance only
   after an explicit OK from the user. Silence, "looks fine so far" or your
   own confidence are not approval.
3. **Minimal context.** Read `bezalel/knowledge/index.md` →
   `modules/<module>/index.md` → the chunk you need, and stop when you have
   enough. Never load a whole source. Pass short handoffs between agents.
4. **Every demand updates the knowledge base.** It closes only after the
   module `status.md` is updated and its decisions are in `bezalel/decisions/`.
5. **Skills are proposed, never imposed.** Proposals go to
   `bezalel/skills-proposed/`; a skill moves to `.claude/skills/` only after
   the user approves it.

## Language

Read the `language` block of `bezalel/context.md` before any task:
`language.conversation` (reply to the user), `language.documents` (spec,
plan, PRD, status, delivery, evals), `language.sources` (`keep-original`).
- Keep client sources and chunks in their original language. Never translate
  a business rule: translation can change its meaning.
- Always in English: folder and file names (kebab-case), frontmatter keys,
  verdicts, evidence tags, agent instructions, skills and templates.
- A document's headings are translated to `language.documents`; ids and paths are not.

## The bezalel/ folder contract

Everything Bezalel writes lives in ONE folder at the project root:

```
bezalel/
├── context.md  stack.md     mode, goal, language · technologies and why
├── skills-proposed/         proposals waiting for approval
├── knowledge/
│   ├── index.md  glossary.md   module map · project terms
│   ├── sources/                original documents as markdown
│   └── modules/<module>/
│       ├── index.md  prd.md  status.md  as-is.md
│       └── chunks/             topic-sized pieces of the sources
├── work/NNNN-slug/
│   ├── request.md  spec.md  plan.md  evals.md  delivery.md
│   └── prototype/  evals/  handoffs/
└── decisions/               one file per decision
```

- Never write project knowledge outside `bezalel/`. Only two exceptions:
  approved skills go to `.claude/skills/`, and the project `CLAUDE.md` gets
  exactly one line pointing to `bezalel/context.md`.
- Never use `src/` (or any code folder) for knowledge; code changes only as
  part of an approved plan. The plugin never stores project data.
- Demand folders: 4 digits and a kebab-case slug (`0001-add-transaction`).
- Never delete or rewrite a source in `knowledge/sources/`.

## Verdicts

Every agent ends its step with one: `approved` (criteria met, the flow
continues), `warning` (can continue, but say what, where and how to fix) or
`blocked` (cannot continue: say why and what unblocks it). A gate is not a
verdict: at a gate, the user decides.

## Agent contract

Every agent:
- Never talks to the user: the caller shows its questions and brings back the
  answers. The caller gives it the demand folder, the templates folder (`<templates>`),
  its mode and, optionally, the user's answers, literally, with the date.
- Never opens `knowledge/sources/`, never kills a process it did not start,
  never uses real personal data, credentials or a production database.
- Changes `spec.md`, `plan.md`, `request.md`, the knowledge base,
  `bezalel/decisions/` or `context.md` only where its own file says so.
- Ends by writing `handoffs/NN-<agent>.md` from `<templates>/handoff.md` (next
  free NN, 300 to 500 tokens, links instead of copies; the next agent reads it
  first) and returning, in `language.conversation`: a short summary, the
  numbered open questions (each with a suggestion) and the verdict.
