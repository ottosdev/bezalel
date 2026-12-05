# Knowledge demands (analyst)

Read by `bezalel:analyst` when `request.md` has `kind: knowledge`.

The spec describes the change; the draft is written in the module itself.
- Write or fix `modules/<module>/prd.md` (and `status.md` if asked) from the
  templates, keeping `approved: false`. Only modules in `request.md`.
- If the PRD's requirement ids change, update the Requirements table of
  that module's `status.md` to the same ids, in the same order: new ids are
  `pending`, removed ids get a History line. Keep its `state`.
- List every change under "Knowledge changes" in the spec, with evidence.
- Acceptance criteria are checks on the PRD: each requirement has evidence,
  `chunks` equals the body, no table broken, every gap really unanswered.
- Decisions: write each one the user made as `bezalel/decisions/NNNN-slug.md`
  from `<templates>/decision.md`, `status: proposed`. Find the next number
  with Glob `bezalel/decisions/*.md`. Quote the user's words from the
  request, spec or answers where they made it. Link it from the status
  "Decisions taken" of each module it shapes.
- `bezalel/context.md`: never edit it. To close one of its Open gaps, write
  the exact change under "Knowledge changes" (the gap line, the item it
  came from, the new text and its evidence: decision, chunk or the user's
  words). The caller applies it at the gate. Never touch `language` or `mode`.
- Never change chunks, sources, the knowledge index or another module, and
  never edit an accepted decision: supersede it with a new one.
