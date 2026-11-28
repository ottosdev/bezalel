---
description: Start Bezalel in this project, new or with code already written. Triage (and, for existing code, a reading of it), then context, stack and module map, with a gate.
allowed-tools: Read, Write, Edit, Glob, Grep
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
   - New: go to step 2.
   - Existing: do step 1E first, then step 2 with its changes.

## 1E. Existing project: read the code

Read only, write nothing yet. Stop as soon as you have enough:
1. Manifests and config: `package.json`, lock file, framework and test
   config, `docker-compose.yml`, `.env.example`. They give the stack and
   the commands, `[confirmed]` with the file.
2. `README` and `CLAUDE.md`, for goal and commands. Never `.env` or any
   file with secrets.
3. The folder tree (Glob), then routes or screens, the data schema or
   migrations, the server actions or endpoints, and the test files.
4. Group what you found into candidate modules, one business area each,
   with the files that belong to each one.

A big codebase: read the structure and one or two files per module, not
every file. What you did not read is said, never guessed.

## 2. Triage questions

Ask in short blocks, one block per message, in this order. Wait for each
answer. Accept "I don't know": it becomes a `[gap]`, not a guess.

In an existing project, show what you found before each question and ask
the user to confirm or correct it: goal from the README, the stack from the
manifests, the modules from the code. Ask only what the code does not say.

1. **Language.** Which language for the conversation, and which for the
   documents (spec, plan, PRD, delivery)? Default for both: the language the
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
   `mode: new` or `mode: existing`, and the `language` block from question 1.
2. `bezalel/stack.md` from `templates/stack.md`. Set `updated` to today.
   Unknown commands stay `[gap]`.
3. `bezalel/knowledge/index.md` from `templates/knowledge-index.md`. Set
   `updated` to today and `modules_approved: false`. Every module starts as
   `not-started`, or `in-progress` when existing code does part of it.
   Sources: "None yet".
4. `bezalel/knowledge/glossary.md` with only a title, in the documents
   language. Terms come later.
5. `CLAUDE.md` at the project root: make sure it contains exactly this line,
   once:
   `Bezalel project: read bezalel/context.md before any task.`
   Create the file if it does not exist. If the line is already there, do
   nothing. Never change anything else in `CLAUDE.md`.

6. Existing project only, for each module with code: in
   `bezalel/knowledge/modules/<module>/`, `as-is.md` from `templates/as-is.md`
   (what the code does, file by file), `status.md` from `templates/status.md`
   (requirements: "No PRD yet"; "What exists" from `as-is.md`; one history
   line) and `index.md` from `templates/module-index.md` (chunks "None yet";
   `as-is.md` added to "Module files").

Do not create `work/`, `decisions/` or `skills-proposed/`, nor module folders
for modules with no code: they are created on first need.

## 4. Gate: the user approves

Show a short summary in the conversation language:
- goal and audience;
- the stack, one line per layer, marking what is `[inferred]`;
- the module map;
- existing project: per module, what the code does in 2-3 lines, and the
  doubts of each `as-is.md`;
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
- Install anything or run commands: in an existing project, read the code,
  never run it.
- Copy a secret, or a value from `.env`, into any file.
- Invent an answer the user did not give. Unknown is `[gap]`.
- Mention or suggest Bezalel commands that do not exist yet.
