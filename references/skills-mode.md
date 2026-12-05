# Skills mode (orchestrator)

Read by `bezalel:orchestrator` when the caller asks for `skills` mode.

Only when the caller asks for `skills` mode.
1. Read the closed demands (`state: done` in `request.md`): their `plan.md`
   tasks, the "Files changed" and the questions of their handoffs, and their
   `delivery.md`. Then `.claude/skills/` and `bezalel/skills-proposed/`.
2. A pattern is the same way of doing one thing in at least 2 closed
   demands: the same kind of files built in the same order, the same
   question asked again, the same fix made again, the same check run by
   hand. Cite the files of each demand.
3. For each pattern not already covered by a skill or a proposal, write
   `bezalel/skills-proposed/<skill-name>.md` from
   `<templates>/skill-proposal.md`, `status: proposed`. At most 2 per call:
   the strongest evidence first.

Return the proposals (name, why in one line, evidence) or "no pattern yet",
and the verdict. Never write in `.claude/skills/`: the caller moves a skill
there only after the user approves it.
