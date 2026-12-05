#!/usr/bin/env python3
"""Static eval: every behavioral obligation of the plugin must still be written
somewhere in the bundle that the command or agent reads (its own file + core skill +
references/). Run before and after the slimming: both must pass 100%.
usage: rules.py <plugin-root>"""
import re, sys, pathlib
root = pathlib.Path(sys.argv[1]).resolve()

def norm(t): return re.sub(r"\s+", " ", t.lower())
def read(p):
    f = root / p
    return norm(f.read_text()) if f.exists() else ""
def bundle(p):
    parts = [read(p), read("skills/bezalel-core/SKILL.md")]
    for r in sorted((root / "references").glob("*.md")) if (root / "references").exists() else []:
        parts.append(norm(r.read_text()))
    return " ".join(parts)

# (file, id, regex) ; template files are checked alone, others as bundle
C = []
def c(f, i, rx): C.append((f, i, rx))

# ---------- core
core = "skills/bezalel-core/SKILL.md"
for i, rx in [
  ("tags", r"confirmed.*inferred.*gap"), ("gap-question", r"gap.*question"),
  ("gate-ok", r"explicit ok"), ("silence", r"silence"), ("min-context", r"index\.md.*modules/<module>/index\.md.*chunk"),
  ("status-decisions", r"status\.md.*decisions"), ("skills-proposed", r"skills-proposed.*\.claude/skills"),
  ("lang-block", r"language\.conversation"), ("lang-docs", r"language\.documents"), ("no-translate", r"never translate"),
  ("english-names", r"kebab-case"), ("bezalel-only", r"never write project knowledge outside .bezalel/"),
  ("claude-md-one-line", r"claude\.md.*exactly one line"), ("no-src", r"never use .src/"),
  ("four-digits", r"4 digits"), ("sources-intact", r"never delete or rewrite a source"),
  ("verdicts", r"approved.*warning.*blocked"), ("gate-not-verdict", r"gate is not a verdict"),
  ("handoff-size", r"300 to 500 tokens"), ("handoff-path", r"handoffs/nn-<agent>\.md"), ("handoff-read-first", r"reads the handoff before|reads it first"),
  ("tree-work", r"work/nnnn-slug/"), ("tree-decisions", r"decisions/"), ("tree-modules", r"modules/<module>/"),
  ("tree-files", r"request\.md.*spec\.md.*plan\.md.*evals\.md.*delivery\.md"),
]: c(core, "core:" + i, rx)

# ---------- agent contract (must hold for every agent bundle)
agents = ["orchestrator", "analyst", "architect", "developer", "qa", "evaluator", "reviewer", "security"]
for a in agents:
    f = f"agents/{a}.md"
    for i, rx in [
      ("no-talk-user", r"never talk(s)? to the user"), ("loads-core", r"bezalel-core"),
      ("no-sources", r"never open(s)? a source in .knowledge/sources"), ("handoff-template", r"handoff\.md"),
      ("verdict-words", r"approved.*warning.*blocked"), ("numbered-questions", r"numbered.*question|open questions|questions"),
      ("conversation-lang", r"language\.conversation"),
    ]: c(f, f"{a}:{i}", rx)

# ---------- role specifics
def role(a, items):
    for i, rx in items: c(f"agents/{a}.md", f"{a}:{i}", rx)
role("orchestrator", [
  ("number", r"highest .nnnn. found \+ 1"), ("kinds", r"feature.*change.*fix.*knowledge.*question"),
  ("vague-blocked", r"too vague.*blocked|blocked.*too vague"), ("split-no-self", r"do not split it yourself"),
  ("sensitive", r"sensitive.*data.*money.*authentication.*access"), ("quick-deep-fm", r"quick.*deep"),
  ("skills-two", r"at most 2 per call"), ("skills-never-write", r"never write in .\.claude/skills/"),
  ("pattern-2", r"at least 2 closed demands"), ("write-only-work", r"never.*write outside .bezalel/work"),
  ("prd-missing-warning", r"prd is missing or has .approved: false"), ("request-state-spec", r"state: spec"),
])
role("analyst", [
  ("draft-revise", r"draft.*revise"), ("never-approve", r"never approve the spec|approved: true"), ("version-plus", r"`version` \+ 1"),
  ("literal-messages", r"copy each user-facing text literally"), ("gap-ask", r"never pick an answer"),
  ("chunks-equal", r"chunks. in the frontmatter equals"), ("decision-proposed", r"status: proposed"),
  ("context-never-edit", r"never edit it"), ("supersede", r"supersede it with a new one"),
  ("contradiction", r"contradicts a chunk"), ("knowledge-demand", r"kind: knowledge"), ("ac-concrete", r"concrete values"),
  ("no-code-plan", r"never.*write code, a plan or a prototype|write code, a plan"),
])
role("architect", [
  ("spec-approved-stop", r"spec\.md. is not .approved: true"), ("prototype-file", r"prototype/index\.html"),
  ("self-contained", r"self-contained"), ("literal-msgs", r"copied literally"), ("suggestion", r"suggestion"),
  ("tasks-dev-qa", r"`developer` for code, `qa` for tests"), ("ac-covered", r"every ac of the spec must be covered"),
  ("decision-pending", r"pending: plan gate"), ("knowledge-to-update", r"knowledge to update"),
  ("quick-no-proto", r"quick: true"), ("proto-none", r"prototype: none"), ("never-approve", r"never approve a prototype or a plan|set .approved: true"),
  ("no-widen", r"never widen scope|widen"),
])
role("developer", [
  ("plan-approved-stop", r"plan\.md. is not .approved: true"), ("only-task-files", r"touch only the files the task lists"),
  ("literal", r"copy every message, label and limit literally"), ("packages", r"install only packages"),
  ("no-secrets", r"never write a secret"), ("env-example", r"\.env\.example"), ("fix-code-only", r"cause is .code."),
  ("no-edit-qa", r"never change a test written by qa"), ("checks", r"type check, lint"), ("done-proof", r"only when its .done when. was proven"),
  ("no-commit", r"commit, push or deploy"), ("rule-id", r"rule id in a short comment"), ("tasks-open", r"tasks_open"),
])
role("qa", [
  ("test-name-ac", r"name starts with its id"), ("literal", r"assert the spec.s texts literally"),
  ("no-product-code", r"never change product code"), ("whole-suite", r"run the whole suite"),
  ("causes", r"`code`.*`test`.*`spec`"), ("no-weaken", r"never skip, delete or loosen a test"), ("ev-id", r"ac-07 ev-03"),
  ("final-every-ac", r"every ac has a passing test"), ("flaky", r"3 runs in a row"), ("coverage-grep", r"grep"), ("modes", r"`test`.*`final`"),
])
role("evaluator", [
  ("modes", r"`eval`.*`delivery`"), ("rounds", r"1 to 3"), ("attack-values", r"negative, zero, the limit"),
  ("attack-dates", r"31/02"), ("attack-empty", r"empty or only spaces"), ("attack-dup", r"duplicates"),
  ("probes-folder", r"bezalel/work/nnnn-slug/evals/"), ("caught-escaped", r"caught.*escaped.*not-tested"),
  ("server-and-screen", r"on the server.*on the screen"), ("skipped", r"checks: skipped"), ("not-run", r"not run"),
  ("done-evidence", r"`done`\s+only with that evidence|`done` only with"), ("knowledge-changes", r"knowledge changes"),
  ("no-invent", r"invent a rule"), ("free-port", r"free port"),
])
role("reviewer", [
  ("must-should", r"`must`.*`should`"), ("causes", r"`code`.*`test`.*`delivery`.*`spec`"), ("sample-5", r"at least 5 acs"),
  ("no-skip-only", r"\.skip.*\.only"), ("scope", r"nothing the spec does not ask for"), ("texts", r"word for word"),
  ("rerun-checks", r"run type check and the unit tests again"), ("no-change", r"never.*change code, tests"),
  ("full-flag", r"--full"), ("not-run-ok", r"not run"), ("taste", r"taste is never a finding"),
])
role("security", [
  ("secrets", r"secrets"), ("packages", r"audit"), ("injection", r"injection"), ("server-validation", r"server validation"),
  ("access", r"\*\*access:\*\*"), ("data", r"personal or financial data in logs"), ("errors", r"stack traces"),
  ("severity", r"`high`.*`medium`.*`low`"), ("high-blocks", r"blocks the closing"), ("no-print-secret", r"never the value"),
  ("local-only", r"anything but the local app"), ("older-risk", r"older than the demand"), ("no-install", r"install or upgrade a package"),
])

# ---------- commands
def cmd(n, items):
    for i, rx in items: c(f"commands/{n}.md", f"{n}:{i}", rx)
cmd("demand", [
  ("flag-quick", r"--quick"), ("flag-deep", r"--deep"), ("deep-opus", r"model: opus"), ("sonnet-default", r"sonnet"),
  ("flags-persist", r"`quick`, `deep`"), ("modules-approved", r"modules_approved"), ("continue", r"4 digits"),
  ("later-messages", r"later messages"), ("spec-gate", r"spec approval|gate: spec"), ("explicit-ok", r"explicit ok"),
  ("silence", r"silence"), ("knowledge-prd", r"prd\.md. gets .approved: true"), ("knowledge-decisions", r"status: accepted"),
  ("knowledge-superseded", r"superseded_by"), ("knowledge-context", r"never change .language. or .mode"),
  ("knowledge-done", r"state: done"), ("quick-skip-proto", r"`plan` if the spec has no screens or `quick: true`|quick: true"),
  ("prototype-gate", r"prototype approved by the user"), ("plan-gate", r"plan v<n> approved by the user"),
  ("tasks-done", r"tasks_done"), ("fix-rounds-3", r"3 fix rounds"), ("final-qa", r"`final` mode"),
  ("only-talker", r"only one who talks to the user"), ("never-answer", r"answer the agents. questions yourself"),
  ("never-code", r"write code or tests yourself"), ("quick-sensitive", r"quick.*sensitive|sensitive.*quick"),
  ("orchestrator-blocked", r"`blocked`: ask the user"), ("split", r"proposed split"), ("build-state", r"`state` to `build`|state: build|set `state: build`"),
  ("done-hint", r"/bezalel:done nnnn"), ("no-proto-quick", r"never.*quick|quick. demand"),
])
cmd("done", [
  ("flags", r"--full.*--rounds|--rounds.*--full"), ("preflight-evals", r"state: evals"), ("already-closed", r"already closed"),
  ("checks-rule", r"data or money.*authentication or access|data.*money.*authentication.*access"), ("quick-skips", r"quick: true"), ("skip-record", r"evals and security skipped"),
  ("eval-3", r"up to 3 rounds"), ("route-code", r"cause `code`"), ("route-test", r"cause `test`"), ("route-spec", r"cause `spec`"),
  ("round3-ask", r"after round 3|after 3 fix rounds"), ("sec-high", r"`high`"), ("sec-medium", r"`medium`"), ("delivery-mode", r"`delivery`\s+mode"),
  ("checks-skipped", r"checks: skipped"), ("review-1", r"1 round"), ("review-rounds-flag", r"--rounds n|--rounds 2"),
  ("must-routes", r"`must`"), ("gate-ok", r"explicit ok"), ("apply-exact", r"exactly as written"),
  ("delivery-approved", r"approved: true"), ("skills-mode", r"`skills`"), ("skill-copy", r"\.claude/skills/<name>/skill\.md"),
  ("declined", r"status: declined"), ("never-close", r"close a demand, or change the knowledge base"), ("never-spec", r"change `spec\.md`"),
  ("only-talker", r"only one who talks to the user"), ("never-code", r"write code, tests or eval cases yourself"),
])
cmd("init", [
  ("exists-stop", r"already exists.*stop|stop.*already exists|if .bezalel/. already exists"), ("new-or-existing", r"new project or an existing one"),
  ("read-only-1E", r"read only, write nothing"), ("seven-questions", r"language.*goal and audience.*stack.*constraints.*layout.*documentation.*modules"),
  ("dont-know-gap", r"i don.t know"), ("claude-md-line", r"bezalel project: read bezalel/context\.md before any task"),
  ("modules-approved-false", r"modules_approved: false"), ("gate", r"explicit ok"), ("inferred-to-confirmed", r"\[inferred\].*\[confirmed\]"),
  ("no-secrets", r"never .env|copy a secret"), ("never-run", r"never run it"), ("never-outside", r"write outside .bezalel/"),
  ("no-work-folders", r"do not create .work/"), ("as-is", r"as-is\.md"),
])
cmd("ingest", [
  ("no-file-stop", r"no file was given"), ("formats", r"markdown, plain text, html, pdf"), ("word-export", r"\.docx"),
  ("source-exists", r"already exists"), ("keep-original", r"never translate, summarize or rewrite"), ("page-markers", r"<!-- page n -->"),
  ("cut-gate", r"gate: write no chunk before|write no chunk before the user.s explicit ok"), ("topic-first", r"cut by topic first"),
  ("never-split", r"never split a table"), ("chunk-size", r"~4k|4k"), ("small-one-chunk", r"under ~4k tokens becomes one chunk"),
  ("gap-module", r"fits no module"), ("chunk-id", r"never reuse or renumber"), ("summary-identical", r"identical in the chunk and in the module index"),
  ("glossary", r"glossary\.md"), ("literal-chunk", r"literally in the source"), ("no-prd", r"create .prd\.md. or .status\.md."), ("only-knowledge", r"write outside .bezalel/knowledge"),
])
# ---------- templates (frontmatter keys that other files depend on)
for t, keys in {
  "request": ["demand", "kind", "modules", "state", "quick", "deep", "sensitive"],
  "plan": ["prototype", "prototype_approved_on", "approved", "approved_on", "chunks", "version"],
  "spec": ["approved", "approved_on", "version", "chunks"],
  "handoff": ["from", "to", "mode", "tasks_done", "tasks_open", "verdict"],
  "delivery": ["approved", "approved_on", "spec_version", "plan_version", "verdict"],
  "evals": ["verdict"], "decision": ["status"], "prd": ["approved", "approved_on"], "status": ["state"],
  "context": ["language", "mode"], "knowledge-index": ["modules_approved"], "chunk": ["id", "module", "source", "summary"],
}.items():
    for k in keys: c(f"templates/{t}.md", f"tpl-{t}:{k}", r"^---\n.*?\b" + re.escape(k) + r"\b.*?\n---" )

fail = 0
for f, i, rx in C:
    if f.startswith("templates/"):
        txt = (root / f).read_text().lower() if (root / f).exists() else ""
        m = re.search(r"^---\n(.*?)\n---", txt, re.S)
        ok = bool(m) and re.search(r"(^|\n)\s*" + re.escape(i.split(":")[1]) + r"\s*:", m.group(1))
    else:
        ok = bool(re.search(rx, bundle(f)))
    if not ok: fail += 1; print("FAIL", i)
print(f"{len(C) - fail}/{len(C)} obligations hold")
sys.exit(1 if fail else 0)
