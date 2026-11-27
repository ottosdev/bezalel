# Bezalel

> In Exodus 31, Bezalel is the craftsman who built the tabernacle exactly
> to the pattern he was given.

Bezalel is a Claude Code plugin for spec-driven development: it guides
anyone from a problem to a delivered system, building exactly to the spec.
It keeps a knowledge base split into modules, runs a team of agents behind
human approval gates, tries to break every delivery, and closes each demand
with a technical report and an updated history.

## Status

Early development: **Phase 4 of 11 done** (see [ROADMAP.md](ROADMAP.md)).

What exists today:
- `.claude-plugin/plugin.json`: the plugin manifest.
- `skills/bezalel-core/SKILL.md`: the core rules every command and agent follows.
- `/bezalel:init` (`commands/init.md`): triage for a new project. It writes
  `bezalel/context.md`, `bezalel/stack.md` and the module map, with a gate.
- `/bezalel:ingest <file>` (`commands/ingest.md`): brings a client document
  into the knowledge base. It keeps the original, shows a cut plan for your
  OK, then writes topic chunks per module and updates the indexes.
- `/bezalel:demand <what you need>` (`commands/demand.md`): opens a demand
  with the `orchestrator` agent and writes its spec with the `analyst` agent,
  asking you the open questions. The spec advances only with your OK.
- `templates/`: context, stack, knowledge index, chunk, module index, PRD,
  status, request and spec.

What does not exist yet: the steps after the spec (prototype, plan, build,
evals), `/bezalel:done`, the existing-project path of init, and the other
agents. They arrive phase by phase, as listed in the roadmap.

## How it works

Five principles no agent breaks (full text in
[skills/bezalel-core/SKILL.md](skills/bezalel-core/SKILL.md)):

1. **Nothing without evidence:** every claim is `confirmed`, `inferred` or `gap`.
2. **The human approves the gates:** spec, prototype and plan wait for your OK.
3. **Minimal context:** index first, then module, then only the chunk needed.
4. **Every demand updates the knowledge base.**
5. **Skills are proposed, never imposed.**

## Where your data lives

The plugin never stores project data. Each project lives in its own folder,
and everything Bezalel writes goes into ONE folder, `bezalel/`, at that
project's root, versioned with the project. Your code is never used to
store knowledge.

## Try it locally

From the root of any project:

```bash
claude --plugin-dir /path/to/bezalel
```

Then run `/bezalel:init` in a new, empty project, and
`/bezalel:ingest <file>` for each client document. Then
`/bezalel:demand <what you need>`.
Installing from GitHub comes in Phase 11.

## Documents

- [ROADMAP.md](ROADMAP.md): the official plan, phase by phase.
- [CHANGELOG.md](CHANGELOG.md): every approved file, in order.
- [docs/storybook.html](docs/storybook.html): the visual overview for
  discussion. The roadmap is the source of truth.
