#!/usr/bin/env python3
"""Does the plugin shorten replies without losing meaning? Plays each case with a real Claude.

  python3 evals/run.py [--model sonnet] [--runs 2] [--arms none,concise,light,full] [--cases a,b]

Arms: none = no plugin; concise = the single line "Answer concisely."; light and full = the plugin;
light-start and full-start = the plugin without its reminder at each message.
Claude runs with no user settings, CLAUDE.md, other plugin or MCP. No judge model: each case lists
patterns the reply must contain (facts, exceptions, warnings), so a miss can be read and checked.
Costs real tokens. Replies are saved in evals/results/ (not in git).
"""
import argparse
import json
import os
import re
import shutil
import statistics
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def plugin_copy(arm, folder):
    """The plugin as shipped, with another starting level: the user's own saved level is never touched."""
    level, _, start_only = arm.partition("-")
    dst = os.path.join(folder, arm, "clear-replies-eval")
    shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", "evals", "tests"))
    manifest = os.path.join(dst, ".claude-plugin", "plugin.json")
    data = json.load(open(manifest))
    data["name"] = "clear-replies-eval"
    json.dump(data, open(manifest, "w"))
    script = os.path.join(dst, "scripts", "clear-replies.sh")
    text = open(script).read()
    assert "\nlevel=full\n" in text
    open(script, "w").write(text.replace("\nlevel=full\n", f"\nlevel={level}\n"))
    if start_only:
        open(os.path.join(dst, "rules", f"reminder-{level}.md"), "w").close()
    return dst


def ask(case, arm, model, tmp, plugins):
    cwd = tempfile.mkdtemp(dir=tmp)
    base = ["claude", "-p", "--model", model, "--setting-sources", "", "--strict-mcp-config",
            "--tools", "", "--output-format", "json"]
    if arm == "concise":
        base += ["--append-system-prompt", "Answer concisely."]
    elif arm != "none":
        base += ["--plugin-dir", plugins[arm]]
    cost, session = 0, None
    for turn in case.get("before", []) + [case["prompt"]]:
        cmd = base + (["--resume", session] if session else [])
        out = subprocess.run(cmd, input=turn, capture_output=True, text=True, cwd=cwd, timeout=300)
        try:
            d = json.loads(out.stdout)
        except ValueError:
            return {"error": (out.stderr or out.stdout)[:300]}
        if d.get("is_error"):
            return {"error": str(d.get("result"))[:300]}
        session, cost = d["session_id"], cost + d["total_cost_usd"]
    text = d["result"]
    missing = [m for m in case["must"] if not re.search(m, text, re.I | re.S)]
    missing += ["NOT " + m for m in case.get("must_not", []) if re.search(m, text, re.I | re.S)]
    words = len(text.split())
    if words < case.get("min_words", 0):
        missing.append(f"at least {case['min_words']} words")
    return {"text": text, "words": words, "missing": missing, "cost": cost}


def select_cases(all_cases, requested, arm_names):
    """Validate a selection before creating files or contacting a model."""
    names = [name.strip() for name in requested.split(",")] if requested else []
    arms = [name.strip() for name in arm_names.split(",")]
    unknown = sorted(set(names) - {case["id"] for case in all_cases})
    if unknown:
        raise ValueError("unknown cases: " + ", ".join(repr(name) for name in unknown))
    unknown_arms = sorted(set(arms) - {"none", "concise", "light", "full", "light-start", "full-start"})
    if unknown_arms:
        raise ValueError("unknown arms: " + ", ".join(repr(name) for name in unknown_arms))
    cases = [c for c in all_cases if (c["id"] in names if names else not c.get("only_when_named"))]
    return cases, arms


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--arms", default="none,concise,light,full")
    ap.add_argument("--cases", default="")
    a = ap.parse_args()
    all_cases = json.load(open(os.path.join(HERE, "evals.json")))
    try:
        cases, arms = select_cases(all_cases, a.cases, a.arms)
    except ValueError as error:
        ap.error(str(error))
    tmp = tempfile.mkdtemp(prefix="clear-replies-")
    plugins = {l: plugin_copy(l, tmp) for l in arms if l not in ("none", "concise")}
    jobs = [(c, arm, i) for c in cases for arm in arms for i in range(a.runs)]
    with ThreadPoolExecutor(12) as pool:
        res = list(pool.map(lambda j: ask(j[0], j[1], a.model, tmp, plugins), jobs))
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    rows = [{"case": c["id"], "arm": arm, "run": i, **r} for (c, arm, i), r in zip(jobs, res)]
    name = os.path.join(HERE, "results", f"{a.model}-{a.arms.replace(',', '+')}.json")
    json.dump(rows, open(name, "w"), ensure_ascii=False, indent=1)
    print("median words".ljust(20) + "".join(x.rjust(10) for x in arms))
    for c in cases:
        line = c["id"].ljust(20)
        for arm in arms:
            w = [r["words"] for r in rows if r["case"] == c["id"] and r["arm"] == arm and "words" in r]
            line += (str(round(statistics.median(w))) if w else "-").rjust(10)
        print(line)
    print("total".ljust(20) + "".join(str(sum(r.get("words", 0) for r in rows if r["arm"] == x)).rjust(10) for x in arms))
    print("complete replies".ljust(20) + "".join(
        f"{sum(r.get('missing') == [] for r in rows if r['arm'] == x)}/{sum(r['arm'] == x for r in rows)}".rjust(10) for x in arms))
    print("cost $".ljust(20) + "".join(f"{sum(r.get('cost', 0) for r in rows if r['arm'] == x):.2f}".rjust(10) for x in arms))
    for r in rows:
        if r.get("error") or r.get("missing"):
            print(f"  {r['case']} / {r['arm']} #{r['run']}: {r.get('error') or 'missing ' + str(r['missing'])}")
    print("replies:", name)


if __name__ == "__main__":
    main()
