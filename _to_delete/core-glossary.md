Removed from skills/bezalel-core/SKILL.md in the slim branch (step 3). Terms are defined where they are used (templates, commands).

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
