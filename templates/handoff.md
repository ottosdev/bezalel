---
demand: NNNN-slug
from: agent              # orchestrator | analyst | architect | developer | qa | evaluator | security | reviewer
to: agent                # the agent or the command that reads it next
mode:                    # draft | revise | prototype | plan | build | fix | test | final | eval | delivery | skills (empty if the agent has one mode)
created: YYYY-MM-DD
updated: YYYY-MM-DD
tasks_done: []           # build only: plan task ids finished in this step (T-01...)
tasks_open: []           # build only: task ids started or asked for and not finished
verdict: approved        # approved | warning | blocked
---

<!--
Template for bezalel/work/NNNN-slug/handoffs/NN-<agent>.md: the short note
one agent leaves for the next one.
- File name: next free 2-digit NN in handoffs/ (Glob), then the agent name.
  Never overwrite an earlier handoff: each step writes a new one.
- 300 to 500 tokens. Link to files instead of copying them. No code, no
  test output pasted: cite the file, the command and the result in one line.
- Frontmatter keys and values stay in English. Translate the section headings
  and write the content in language.documents. Ids stay as they are.
- tasks_done and tasks_open are the build record: the plan is never edited
  to track progress. A task is done only when its "Done when" is proven.
- Drop a section that has nothing to say, except "Verdict".
- Remove these comments once the file is filled.
-->

# Handoff {{NN}} · {{from}} → {{to}}

## What was done
- {{result}}: [{{file}}]({{relative path}}) ({{task id or AC ids}})

## What was not done
- {{item}}: {{why}} ({{task id}})

## Files changed
<!-- Build only. Every path is in the plan's task, or the reason is given. -->
- `{{path}}` ({{new | changed}}, {{task id}})

## Checks run
<!-- Build only. One line per command: command, result, what it proves. -->
| Command | Result | Proves |
|---|---|---|
| `{{command}}` | {{passed N / failed N}} | {{AC ids or "nothing broke"}} |

## Failures
<!-- qa, evaluator, security and reviewer. One line per failure, for the
agent that fixes it: its id, what was expected, what was seen, the cause. -->
- {{test name}} ({{AC id}}): expected "{{spec text}}", got "{{actual}}". Cause: {{code | test | spec}} [{{evidence tag}}]

## Open questions
- {{question}} ({{task id}}), suggestion: {{suggestion or "none"}}

## Risks and requests outside the demand folder
- {{risk or request}} [{{evidence tag}}] ({{from what}})

## Verdict
- {{approved | warning | blocked}}: {{one line: why, and what unblocks it}}
