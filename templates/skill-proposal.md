---
name: {{skill-name}}     # kebab-case, English: the folder name in .claude/skills/
status: proposed         # proposed | approved | declined
proposed: YYYY-MM-DD
decided_on:              # YYYY-MM-DD, filled when the user decides
seen_in: []              # demand folders where the pattern appeared: [0001-..., 0006-...]
---

<!--
Template for bezalel/skills-proposed/<skill-name>.md: a pattern seen in this
project, written as a skill the user can approve. Written by the
orchestrator in `skills` mode.
- A proposal needs the same pattern in at least 2 closed demands, with the
  files that show it. One occurrence is not a pattern.
- The part between the two "SKILL.md" markers is the skill itself, ready to
  be copied as `.claude/skills/<skill-name>/SKILL.md`: its own frontmatter
  (name, description), then short, imperative instructions in English.
- The skill describes how THIS project does it, citing its own files. Never
  generic advice, never a rule the spec or the decisions do not support.
- Never more than ~80 lines inside the skill. No code blocks longer than 10
  lines: cite the file that is the example instead.
- Frontmatter keys and values stay in English. The "Why" and "Evidence"
  sections are in language.documents; the skill itself is in English.
- Remove these comments once the file is filled.
-->

# Skill proposal · {{skill-name}}

## Why
<!-- 2-4 lines: what keeps repeating, and what goes wrong or costs time
without the skill. -->
{{reason}} [confirmed] ({{demand ids, handoffs}})

## Evidence
- {{demand}}: {{what was done the same way}} (`{{file}}`)
- {{demand}}: {{what was done the same way}} (`{{file}}`)

## Who uses it
- {{agent or situation}}: {{when it loads}}

## Overlaps
<!-- Existing skills in .claude/skills/ or rules in bezalel-core that already
say part of this. "None" if none. -->
- {{skill or rule}}: {{what overlaps}}

<!-- SKILL.md starts below this line -->
---
name: {{skill-name}}
description: {{one or two sentences: what it does and exactly when to load it}}
---

# {{Skill title}}

{{Instructions: short, imperative, numbered when order matters. Each one cites
the project file that shows it.}}
<!-- SKILL.md ends above this line -->
