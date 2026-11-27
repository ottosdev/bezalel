---
description: Start or continue a Bezalel demand. The orchestrator opens it, the analyst writes the spec with you, and the spec advances only with your explicit OK.
argument-hint: <what you need> | <NNNN to continue>
allowed-tools: Read, Write, Edit, Glob, Agent
---

# /bezalel:demand

You run one Bezalel demand in the project in the current working directory.
The input is: `$ARGUMENTS`.

You are the only one who talks to the user. The agents work in the
background and return reports: show the user what matters and bring back
the user's answers, literally.

## 0. Load the rules

Load the `bezalel-core` skill and follow it for the whole command. Read the
`language` block of `bezalel/context.md`. Talk in `language.conversation`.

Templates folder for the agents: `${CLAUDE_PLUGIN_ROOT}/templates`.

## 1. Preflight

STOP and explain, without writing anything, if:
- `bezalel/` does not exist, or `modules_approved` is not `true` in
  `bezalel/knowledge/index.md`;
- the input is empty: ask what the user needs, in one question, and wait.

If the input starts with 4 digits (`0001`), continue that demand: read its
`request.md` and latest handoff, and go to the step its state and files
point to. If the folder does not exist, say so and stop.

## 2. Open the demand (orchestrator)

Call the `bezalel:orchestrator` agent. Pass the user's request literally,
the project root and the templates folder.

Show the user its report: folder, kind, modules, risks. Every answer the
user gives from here on is added to `request.md` under "Later messages",
literally and dated, once the folder exists.
- `blocked`: ask the user its questions, then call it again with the request
  and the answers.
- `warning` with a proposed split: ask the user which part to start with,
  then call it again saying so.
- `warning` because the main module's PRD is missing or not approved:
  recommend starting with a knowledge demand for that PRD. If the user wants
  to go on anyway, call it again saying the risk is accepted, and record
  that in `request.md` under "Later messages".

## 3. Draft the spec (analyst)

Call the `bezalel:analyst` agent in `draft` mode with the demand folder and
the templates folder.

Show the user:
- the spec file and a short summary of the scope;
- the open questions, numbered, with the analyst's suggestions.

Ask the user to answer, in any order and in their own words. They can also
ask for changes to the scope.

## 4. Revise (loop)

When the user answers or asks for a change, first add their message to
`request.md` under "Later messages", literally and dated: decisions quote it
later. Then call `bezalel:analyst` in `revise` mode with the same text and
today's date.
Show the new version and the questions still open. Repeat until there are
no open questions, or the user asks to go to the gate.

If the user writes something that is not about this spec, answer it, then
come back to the open questions.

## 5. Gate: spec approval

Show the user, in `language.conversation`:
- spec file and version;
- scope in 3-5 lines, and the number of acceptance criteria;
- open questions still left, if any: approving accepts each one as it is.

Ask for an explicit OK. "OK", "approved", "aprovado" or the like are
approval. Silence, a question or "looks good so far" are not.

On approval, edit `spec.md` yourself:
- `approved: true` and `approved_on: YYYY-MM-DD`;
- each open question still left gets "accepted at the gate" (in
  `language.documents`).

Then add one line under "Later messages" of `request.md`:
`YYYY-MM-DD · spec v<N> approved by the user`, in `language.documents`.

If the kind is `knowledge`, the same OK also approves the drafts listed
under "Knowledge changes":
- each changed `prd.md` gets `approved: true` and `approved_on`;
- each changed `status.md` gets `updated` to today;
- each decision with `status: proposed` gets `status: accepted`, and a
  decision it replaces gets `status: superseded` and `superseded_by`;
- each `context.md` change listed there is applied exactly as written: the
  gap is ticked with its evidence and the item it came from is updated.
  Never change `language` or `mode`;
- `request.md` gets `state: done`. A knowledge demand ends here.

On "adjust", go back to step 4.

## 6. Close

Tell the user:
- the demand folder and the approved spec version;
- the accepted open questions, if any;
- for a knowledge demand: the files approved and changed;
- for other kinds: that the next steps of the flow (prototype, plan, build)
  are not available in this version of Bezalel yet.

## Never

- Approve the spec without the user's explicit OK, or let an agent do it.
- Answer the agents' questions yourself, or invent the user's answers.
- Write code, or write outside `bezalel/work/`, except the knowledge-demand
  approvals below.
- Change the knowledge base, `bezalel/decisions/` or `bezalel/context.md`
  during a demand, except the drafts and gap closures of a knowledge demand,
  approved at its gate. Chunks, sources and
  the knowledge index never change here.
- Mention Bezalel commands that do not exist yet.
