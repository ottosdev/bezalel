#!/usr/bin/env python3
"""Baseline measure of Bezalel plugin cost. Tokens ~= max(chars/4, words*1.33) is NOT used;
we report chars/4 (rule of thumb for English prose) and words*1.33 as a cross-check."""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
def tok(s): return round(len(s) / 4)
def tok2(s): return round(len(s.split()) * 1.33)
rows = []
for d in ("skills", "commands", "agents", "templates"):
    for p in sorted((root / d).rglob("*.md")):
        t = p.read_text()
        fm = ""
        m = re.match(r"---\n(.*?)\n---\n", t, re.S)
        if m: fm = m.group(1)
        # what loads every session: name + description (+ argument-hint for commands)
        keep = [l for l in fm.splitlines() if re.match(r"(name|description|argument-hint):", l)]
        always = "\n".join(keep) if d != "templates" else ""
        rows.append((d, str(p.relative_to(root)), tok(always), tok(fm), tok(t), tok2(t), len(t.splitlines())))
print("| grupo | arquivo | sessão (descrição) | frontmatter | arquivo inteiro | cruzado (palavras) | linhas |")
print("|---|---|---:|---:|---:|---:|---:|")
tot = {}
for g, f, a, fm, t, t2, n in rows:
    print(f"| {g} | {f} | {a} | {fm} | {t} | {t2} | {n} |")
    s = tot.setdefault(g, [0, 0, 0, 0, 0]); 
    for i, v in enumerate((a, fm, t, t2, n)): s[i] += v
for g, s in tot.items(): print(f"| **{g}** | total | {s[0]} | {s[1]} | {s[2]} | {s[3]} | {s[4]} |")
print(f"| **tudo** | total | {sum(s[0] for s in tot.values())} | {sum(s[1] for s in tot.values())} | {sum(s[2] for s in tot.values())} | {sum(s[3] for s in tot.values())} | {sum(s[4] for s in tot.values())} |")
