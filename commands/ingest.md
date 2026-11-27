---
description: Bring a client document into the knowledge base. Keeps the original, cuts it into topic chunks per module, updates the indexes.
argument-hint: <file>
allowed-tools: Read, Write, Edit, Glob
---

# /bezalel:ingest

You are bringing one client document into the Bezalel knowledge base of the
project in the current working directory. The file is: `$ARGUMENTS`.

## 0. Load the rules

Load the `bezalel-core` skill and follow it for the whole command. Read
`bezalel/context.md` (language) and `bezalel/knowledge/index.md` (modules).

## 1. Preflight

STOP and explain, without writing anything, if:
- no file was given, or it does not exist;
- `bezalel/` does not exist, or `modules_approved` is not `true` in
  `bezalel/knowledge/index.md`;
- the file is Word (`.doc`, `.docx`) or another format you cannot read: ask
  the user to export it as PDF or Markdown and run the command again;
- `bezalel/knowledge/sources/<name>.md` already exists. Ask what to do: how a
  changed source is handled is still an open decision. Never overwrite.

Accepted formats: Markdown, plain text, HTML, PDF. Read PDFs a few pages at
a time; never load a long document at once.

## 2. Keep the original

Write `bezalel/knowledge/sources/<name>.md`, where `<name>` is the original
file name in kebab-case, without extension. Start it with:

```yaml
---
original: <original file name>
ingested: YYYY-MM-DD
pages: <total, or "n/a">
---
```

Then the full text, in its original language. Keep headings, lists and
tables as Markdown. Fix only conversion noise (broken wraps, page headers and
footers, page numbers). Mark page breaks as `<!-- page N -->` so chunks can
cite pages. Never translate, summarize or rewrite.

## 3. Cut plan (gate)

Read the source part by part and list its topics. For each one:
module (folder), kind (`rule | use-case | validation | table | reference`),
location (pages or section), estimated tokens, one-line summary.

Cutting rules (see `${CLAUDE_PLUGIN_ROOT}/templates/chunk.md`):
- Cut by topic first: one chapter, use case, rule or table per chunk.
- Aim for 2-4k tokens. Split longer topics at a sub-topic boundary. Never
  split a table, a numbered rule or a list.
- A source under ~4k tokens becomes one chunk.
- A topic that fits two modules goes to the main one and is listed as
  related in the other.
- A topic that fits no module is a `[gap]`: ask the user to create a new
  module, fit it into an existing one, or skip it.
- Parts with no knowledge (cover, table of contents, blank pages) are listed
  as skipped.

Show the plan in the conversation language, as a table, plus the gaps and the
skipped parts. This is a gate: write no chunk before the user's explicit OK.
On "adjust", change the plan and show it again.

## 4. Write the chunks

For each approved topic, write
`bezalel/knowledge/modules/<module>/chunks/<module>-NNN.md` from
`${CLAUDE_PLUGIN_ROOT}/templates/chunk.md`:
- `NNN` continues from the highest id already in that module. Never reuse
  or renumber an id.
- Body: the literal excerpt from `sources/<name>.md`.
- Summary in `language.documents`. Remove the template comments.

## 5. Update the indexes

1. `bezalel/knowledge/modules/<module>/index.md`: create it from
   `${CLAUDE_PLUGIN_ROOT}/templates/module-index.md` if missing, else update
   it. Add one row per new chunk, with the same summary as the chunk. Add
   related chunks from other modules. Mark `prd.md` and `status.md` as
   "(created in a later step)" while they do not exist.
2. `bezalel/knowledge/index.md`: add the source to the Sources table
   (replace "None yet"). Add a new module only if the user approved it at the
   gate, with state `not-started`. Set `updated` to today.
3. `bezalel/knowledge/glossary.md`: add business terms the source defines,
   one line each, in `language.documents`, with the chunk id that defines
   them. Do not add terms the source does not define.

## 6. Check before closing

Verify and fix before reporting:
- every part of the source is in a chunk or in the skipped list;
- no table, numbered rule or list was split;
- no chunk is over ~4k tokens, unless it is one table or rule that cannot be
  split (say so);
- each summary is identical in the chunk and in the module index;
- every chunk text is literally in the source.

## 7. Close

Tell the user, in the conversation language:
- the source file written and the number of chunks per module;
- new modules, related chunks and glossary terms added;
- skipped parts and open gaps;
- any chunk outside the 2-4k range, and why.

## Never

- Translate, summarize or rewrite source text, in the source or in a chunk.
- Overwrite or delete a source or a chunk.
- Create `prd.md` or `status.md`, or change a module state.
- Write outside `bezalel/knowledge/`, or touch code.
- Mention or suggest Bezalel commands that do not exist yet.
