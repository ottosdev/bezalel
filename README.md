# Bezalel

> In Exodus 31, Bezalel is the craftsman who built the tabernacle exactly
> to the pattern he was given.

Bezalel is a Claude Code plugin for spec-driven development: it guides
anyone from a problem to a delivered system, building exactly to the spec.
It keeps a knowledge base split into modules, runs a team of agents behind
human approval gates, tries to break every delivery, and closes each demand
with a delivery report and an updated history.

## Status

All 12 phases of the [ROADMAP.md](ROADMAP.md) are written. Open source under
the [MIT license](LICENSE).

What exists today:
- `.claude-plugin/plugin.json`: the plugin manifest.
- `skills/bezalel-core/SKILL.md`: the core rules every command and agent follows.
- `/bezalel:init` (`commands/init.md`): triage for a new project, or for an
  existing one: it reads the code without running it and writes an
  `as-is.md` per module. Then `bezalel/context.md`, `bezalel/stack.md` and
  the module map, with a gate.
- `/bezalel:ingest <file>` (`commands/ingest.md`): brings a client document
  into the knowledge base. It keeps the original, shows a cut plan for your
  OK, then writes topic chunks per module and updates the indexes.
- `/bezalel:demand <what you need>` (`commands/demand.md`): the `orchestrator`
  opens the demand, the `analyst` writes the spec, the `architect` draws the
  prototype and writes the plan, each with its gate. Then the `developer`
  writes the code task by task and the `qa` proves each acceptance criterion
  with tests.
- `/bezalel:done <NNNN>` (`commands/done.md`): the `evaluator` tries to break
  the delivery, `security` checks what changed, the `reviewer` compares code,
  spec, plan and `delivery.md`; fixes go back to the developer and qa, at
  most 3 rounds before you decide. At the closing gate the knowledge base is
  updated, and the `orchestrator` proposes project skills from repeated
  patterns, which move to `.claude/skills/` only with your OK.
- `templates/`: context, stack, knowledge index, chunk, module index, PRD,
  status, as-is, decision, request, spec, plan, handoff, evals, delivery and
  skill proposal.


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

## Install

Inside Claude Code:

```
/plugin install bezalel --marketplace ottosdev/bezalel
```

Then, at the root of your project, run `/bezalel:init` (new or existing
project), `/bezalel:ingest <file>` for each client document,
`/bezalel:demand <what you need>`, and `/bezalel:done <NNNN>` when it is
built. Older Claude Code versions, updating, uninstalling and using a local
copy with `--plugin-dir`: see the playbook,
[docs/playbook.html](docs/playbook.html).

## Documents


- [ROADMAP.md](ROADMAP.md): the official plan, phase by phase.
- [CHANGELOG.md](CHANGELOG.md): every approved file, in order.
- [docs/storybook/index.html](docs/storybook/index.html): the storybook tells
  and explains, one page at a time: a demo of a real session, the concepts
  behind it (SDD, SDLC and the theory behind each piece), the flow and the
  plan. The roadmap is the source of truth.
- [docs/playbook.html](docs/playbook.html): the playbook is for doing:
  install, first steps, what to do in each situation, how to answer the
  gates, the closing checklist and how to publish a version.
