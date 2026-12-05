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
  with tests. `--quick` skips the prototype (and, in `/bezalel:done`, the
  evaluator and security) for small demands; `--deep` runs the `analyst` and
  `architect` on `opus` instead of `sonnet`.
- `/bezalel:done <NNNN>` (`commands/done.md`): when the demand writes or exposes data
  or money, or changes authentication or access (or with `--full`), the `evaluator` tries to
  break the delivery and `security` checks what changed. The `reviewer`
  compares code, spec, plan and `delivery.md` in 1 round (up to 3 with
  `--rounds 3`); fixes go back to the developer and qa. At the closing gate the knowledge base is
  updated, and the `orchestrator` proposes project skills from repeated
  patterns, which move to `.claude/skills/` only with your OK.
- `references/`: knowledge-demand, knowledge-gate and skills-mode rules, read
  only in those modes.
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
copy with `--plugin-dir`: see the guide, [docs/guia.html](docs/guia.html).

## Documents


- [ROADMAP.md](ROADMAP.md): the official plan, phase by phase.
- [CHANGELOG.md](CHANGELOG.md): every approved file, in order.
- [docs/guia.html](docs/guia.html): the one guide, in pt-BR: how to install
  and use Bezalel, what each command and agent does, what inspired it and the
  theory behind it.
