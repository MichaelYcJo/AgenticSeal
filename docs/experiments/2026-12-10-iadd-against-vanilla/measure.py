"""measure.py <run-dir>...: the whole cost of each end-to-end run, every session and sub-agent."""

import collections
import datetime
import glob
import json
import os
import subprocess
import sys


def _lines(path):
    with open(path, encoding="utf-8", errors="ignore") as handle:
        yield from handle


def _json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def _text(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


W = dict(
    input_tokens=1,
    output_tokens=5,
    cache_creation_input_tokens=1.25,
    cache_read_input_tokens=0.1,
)


def tally(path):
    seen = {}
    for line in _lines(path):
        try:
            e = json.loads(line)
        except Exception:
            continue
        m = e.get("message")
        if (
            isinstance(m, dict)
            and m.get("role") == "assistant"
            and m.get("usage")
            and m.get("id")
        ):
            seen[m["id"]] = m["usage"]
    return len(seen), sum(
        sum((u.get(k) or 0) * v for k, v in W.items()) for u in seen.values()
    )


print(
    "| Run | Side | Session cost (USD) | Minutes | Calls (all) | Weight (all) | Weight by party | Branch diff outside agentory/ | Exit |"
)
print("|---|---|---|---|---|---|---|---|---|")
for d in sys.argv[1:]:
    j = _json(os.path.join(d, "run.json"))
    sid = j.get("session_id")
    cost = j.get("total_cost_usd") or 0
    main = glob.glob(os.path.expanduser(f"~/.claude/projects/*/{sid}.jsonl"))
    subs = glob.glob(
        os.path.expanduser(f"~/.claude/projects/*/{sid}/subagents/*.jsonl")
    )
    by = collections.Counter()
    calls = 0
    for f in main:
        n, w = tally(f)
        calls += n
        by["session"] += w
    for f in subs:
        try:
            t = (_json(f[:-6] + ".meta.json").get("agentType") or "?").replace(
                "agentic:", ""
            )
        except Exception:
            t = "?"
        n, w = tally(f)
        calls += n
        by[t] += w
    tot = sum(by.values())
    t0 = datetime.datetime.fromisoformat(
        _text(os.path.join(d, "start")).strip().replace("Z", "+00:00")
    )
    t1 = datetime.datetime.fromisoformat(
        _text(os.path.join(d, "end")).strip().replace("Z", "+00:00")
    )
    repo = os.path.join(d, "owlery")
    br = subprocess.run(
        ["git", "-C", repo, "branch", "--show-current"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    ).stdout.strip()
    st = subprocess.run(
        [
            "git",
            "-C",
            repo,
            "diff",
            "--shortstat",
            "main...HEAD",
            "--",
            ".",
            ":!agentory",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
    ).stdout.strip()
    parts = ", ".join(f"{k} {v / 1e6:.2f}M" for k, v in by.most_common())
    print(
        f"| {os.path.basename(d)} | {_text(os.path.join(d, 'side')).strip()} | {cost:.2f} | {(t1 - t0).seconds / 60:.0f} | {calls} | {tot / 1e6:.2f}M | {parts} | `{br}`: {st} | {_text(os.path.join(d, 'exit')).strip()} |"
    )
