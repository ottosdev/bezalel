---
description: Start Bezalel in this project. Triage, then context, stack and module map, with a gate.
allowed-tools: Read, Write, Edit, Glob
---

# /bezalel:init

You are running the Bezalel triage for the project in the current working
directory. Goal: leave the project with `bezalel/context.md`,
`bezalel/stack.md` and `bezalel/knowledge/index.md`, all approved by the user.

## 0. Load the rules

Load the `bezalel-core` skill and follow it for the whole command: evidence
tags, gates, language and the `bezalel/` folder contract.

## 1. Preflight

1. If `bezalel/` already exists at the project root, STOP. Tell the user what
   you found and ask what to do. Never overwrite or merge on your own.
2. Ask: is this a new project or an existing one (with code already written)?
   - New: continue.
   - Existing: say that the existing-project path is not available in this
     version of Bezalel yet, and STOP without writing anything.

## 2. Triage questions

Ask in short blocks, one block per message, in this order. Wait for each
answer. Accept "I don't know": it becomes a `[gap]`, not a guess.

1. **Language.** Which language for the conversation, and which for the
   documents (spec, plan, PRD, report)? Default for both: the language the
   user is writing in. From here on, talk in the conversation language.
2. **Goal and audience.** What is the system, in one sentence, and who uses it?
3. **Stack.** Which language and framework? The user may answer "suggest one":
   then propose a stack that fits the goal and constraints, with one reason per
   layer, tagged `[inferred]` until the user approves it.
4. **Constraints.** Any technology that is mandatory or forbidden (database,
   authentication, hosting)? Any other hard limit?
5. **Layout.** Is there a layout pattern or design system already? "None yet"
   is a valid answer.
6. **Documentation.** Is there client or business documentation? Only record
   that it exists and what it is. Do not read or import it now.
7. **Modules.** Which modules does the user already see? If they don't know,
   suggest modules from the goal, tagged `[inferred]`, and let them adjust.
   Module folder names: English kebab-case. Display names: documents language.

If an answer contradicts an earlier one, point it out and ask which one holds.

## 3. Write the files

Templates live in `${CLAUDE_PLUGIN_ROOT}/templates/`. For each file: read the
template, fill it, translate the headings, write the content in
`language.documents`, tag every item, remove the template comments.

1. `bezalel/context.md` from `templates/context.md`. Set `created` to today,
   `mode: new`, and the `language` block from question 1.
2. `bezalel/stack.md` from `templates/stack.md`. Set `updated` to today.
   Unknown commands stay `[gap]`.
3. `bezalel/knowledge/index.md` from `templates/knowledge-index.md`. Set
   `updated` to today and `modules_approved: false`. Every module starts as
   `not-started`. Sources: "None yet".
4. `bezalel/knowledge/glossary.md` with only a title, in the documents
   language. Terms come later.
5. `CLAUDE.md` at the project root: make sure it contains exactly this line,
   once:
   `Bezalel project: read bezalel/context.md before any task.`
   Create the file if it does not exist. If the line is already there, do
   nothing. Never change anything else in `CLAUDE.md`.

Do not create module folders, `work/`, `decisions/` or `skills-proposed/`:
they are created on first need.

## 4. Gate: the user approves

Show a short summary in the conversation language:
- goal and audience;
- the stack, one line per layer, marking what is `[inferred]`;
- the module map;
- every open `[gap]`, as a question.

Ask the user to approve or adjust. This is a gate: only an explicit OK passes.
- Adjust: apply the change to the files, then show the summary again.
- OK: turn every approved `[inferred]` into `[confirmed]` (cite that the
  user approved it in init, written in `language.documents`), and set
  `modules_approved: true` in
  `bezalel/knowledge/index.md`.

Gaps the user chose not to answer stay `[gap]` in "Open gaps" of
`context.md`. That is fine: they do not block the gate.

## 5. Close

Tell the user, in the conversation language:
- the files created or changed, with their paths;
- the open gaps, if any;
- that the project knowledge now lives in `bezalel/`.

## Never

- Write outside `bezalel/` and the one line in `CLAUDE.md`.
- Create, change or delete code, or any folder outside `bezalel/`.
- Install anything or run commands.
- Invent an answer the user did not give. Unknown is `[gap]`.
- Mention or suggest Bezalel commands that do not exist yet.
