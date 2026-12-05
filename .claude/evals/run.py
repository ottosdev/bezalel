#!/usr/bin/env python3
"""LLM scenario eval. usage: run.py <plugin-root> <out-dir>"""
import json, re, sys, subprocess, pathlib, concurrent.futures as cf
root = pathlib.Path(sys.argv[1]).resolve(); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
sc = json.load(open(pathlib.Path(__file__).parent / "scenarios.json"))
def bundle(files):
    parts = []; seen = set()
    def add(f):
        p = root / f
        if f in seen or not p.exists(): return
        seen.add(f); t = p.read_text(); parts.append(f"=== {f} ===\n{t}")
        for r in sorted((root / "references").glob("*.md")) if (root / "references").exists() else []:
            if r.name in t: add(f"references/{r.name}")
    for f in files: add(f)
    add("skills/bezalel-core/SKILL.md")
    return "\n\n".join(parts)
def run(s):
    prompt = ("These are the instruction files of a Claude Code plugin command or agent. Follow them exactly as written.\n\n<files>\n"
              + bundle(s["files"]) + "\n</files>\n\nScenario: " + s["q"] +
              "\n\nAnswer in at most 140 words, as bullets: the exact steps or decisions, as the files require. Answer in English. Do not use tools.")
    r = subprocess.run(["claude", "-p", "--model", "sonnet", "--tools", "", "--no-session-persistence"],
                       input=prompt, capture_output=True, text=True, timeout=300)
    ans = r.stdout.strip(); (out / f"{s['id']}.txt").write_text(ans)
    low = ans.lower()
    ok = all(re.search(p, low) for p in s["all"]) and not any(re.search(p, low) for p in s["none"])
    return s["id"], ok, [p for p in s["all"] if not re.search(p, low)] + [("forbidden:" + p) for p in s["none"] if re.search(p, low)]
with cf.ThreadPoolExecutor(6) as ex:
    res = sorted(ex.map(run, sc))
for i, ok, miss in res: print("PASS" if ok else "FAIL", i, miss if miss else "")
print(f"{sum(1 for _,ok,_ in res if ok)}/{len(res)} scenarios pass")
