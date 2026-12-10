"""timeline.py <session jsonl> [--item ID] [--since ISO --until ISO]: where a run's time and tokens went, by step.

Sub-agents: one row per spawn (type, start, end, minutes, calls, weight).
The session itself: its tool calls by kind, with the wall time from each call to its result,
and its own turns (model time between a result and the next call).
For a vanilla session the same split is printed, plus the time before its first code edit.
--item keeps only sub-agents whose first prompt names that work item id, and session calls
inside the window those sub-agents span (or --since/--until).
"""

import argparse
import collections
import datetime
import glob
import json
import re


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


def ts(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def kind(name, inp):
    c = inp.get("command", "") if isinstance(inp, dict) else ""
    if name == "Agent":
        return "spawn an agent"
    if name == "Bash":
        if re.search(r"scripts/gate\.mjs|agentic gate|bin/agentic gate", c):
            return "broad gate / preflight"
        if re.search(r"pr-body|pr-wait|pr-merge|chain_check", c):
            return "pull-request checks"
        if re.search(r"test-in-electron|vitest|pnpm .*test|bin/test|tests-reading", c):
            return "tests"
        if re.search(r"typecheck|tsc\b|eslint|ruff", c):
            return "typecheck / lint"
        if re.search(r"mutat", c):
            return "mutation"
        # exempt from root_name: matches the records path inside a transcript's commands, not this repository's root
        if re.search(r"agentory/threads", c):
            return "records"
        if re.search(
            r"git (-C \S+ )?(commit|add|push|merge|switch|checkout|branch)", c
        ):
            return "git write"
        if re.search(r"git |gh ", c):
            return "git / gh read"
        if re.search(r"\b(grep|rg|find|sed -n|cat|head|tail|ls|wc)\b", c):
            return "read / search"
        return "other command"
    if name in ("Read", "Grep", "Glob"):
        p = inp.get("file_path", "") if isinstance(inp, dict) else ""
        return "records" if "/agentory/" in p else "read / search"
    if name in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        p = inp.get("file_path", "") if isinstance(inp, dict) else ""
        return "records" if "/agentory/" in p else "edit code"
    if name == "AskUserQuestion":
        return "ask the person"
    return "other tool"


def read(path):
    """events: list of (time, kind of entry, payload)"""
    uses, results, usage, times, first_prompt = {}, {}, {}, [], None
    for line in _lines(path):
        try:
            e = json.loads(line)
        except Exception:
            continue
        t = e.get("timestamp")
        if t:
            times.append(t)
        m = e.get("message") or {}
        if first_prompt is None and e.get("type") == "user":
            c = m.get("content")
            first_prompt = c if isinstance(c, str) else json.dumps(c)
        if m.get("role") == "assistant":
            if m.get("usage") and m.get("id"):
                usage[m["id"]] = m["usage"]
            for b in m.get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use" and t:
                    uses[b["id"]] = (t, b["name"], b.get("input") or {})
        elif m.get("role") == "user" and isinstance(m.get("content"), list):
            for b in m["content"]:
                if isinstance(b, dict) and b.get("type") == "tool_result" and t:
                    results[b.get("tool_use_id")] = t
    w = sum(sum((u.get(k) or 0) * v for k, v in W.items()) for u in usage.values())
    return dict(
        uses=uses,
        results=results,
        calls=len(usage),
        weight=w,
        times=sorted(times),
        prompt=first_prompt or "",
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("session")
    ap.add_argument("--item")
    ap.add_argument("--since")
    ap.add_argument("--until")
    a = ap.parse_args()
    s = read(a.session)
    subdir = a.session[:-6] + "/subagents"
    subs = []
    for f in glob.glob(subdir + "/*.jsonl"):
        try:
            t = (_json(f[:-6] + ".meta.json").get("agentType") or "?").replace(
                "agentic:", ""
            )
        except Exception:
            t = "?"
        r = read(f)
        if a.item:
            m = re.search(r"(17\d{8})-[a-z0-9-]+", r["prompt"])
            if not m or m.group(1) != a.item:
                continue
        if r["times"]:
            subs.append((r["times"][0], r["times"][-1], t, r))
    subs.sort()
    since = (
        ts(a.since)
        if a.since
        else (
            ts(subs[0][0])
            if (a.item and subs)
            else (ts(s["times"][0]) if s["times"] else None)
        )
    )
    until = (
        ts(a.until)
        if a.until
        else (
            ts(subs[-1][1])
            if (a.item and subs)
            else (ts(s["times"][-1]) if s["times"] else None)
        )
    )
    print(
        f"window {since:%H:%M:%S} to {until:%H:%M:%S} UTC: {(until - since).total_seconds() / 60:.0f} minutes"
    )
    if subs:
        print("\n| Step (sub-agent) | Start | Minutes | Calls | Weight |")
        print("|---|---|---|---|---|")
        for a0, a1, t, r in subs:
            print(
                f"| {t} | {ts(a0):%H:%M} | {(ts(a1) - ts(a0)).total_seconds() / 60:.0f} | {r['calls']} | {r['weight'] / 1e6:.2f}M |"
            )
        print(
            f"| all sub-agents | | {sum((ts(b) - ts(x)).total_seconds() for x, b, _, _ in subs) / 60:.0f} (summed) | {sum(r['calls'] for *_, r in subs)} | {sum(r['weight'] for *_, r in subs) / 1e6:.2f}M |"
        )
    # the session's own tool time by kind, inside the window
    tk = collections.Counter()
    nk = collections.Counter()
    first_edit = None
    for tid, (t0, name, inp) in s["uses"].items():
        if not (since <= ts(t0) <= until):
            continue
        k = kind(name, inp)
        t1 = s["results"].get(tid)
        if t1:
            tk[k] += (ts(t1) - ts(t0)).total_seconds()
            nk[k] += 1
        if k == "edit code" and (first_edit is None or ts(t0) < first_edit):
            first_edit = ts(t0)
    span = (until - since).total_seconds()
    tool_total = sum(tk.values())
    print("\n| The session itself: tool time by kind | Calls | Minutes |")
    print("|---|---|---|")
    for k, v in tk.most_common():
        print(f"| {k} | {nk[k]} | {v / 60:.1f} |")
    print(
        f"| the model's own turns (window minus tool time; overlaps where tools ran in parallel) | | {(span - tool_total) / 60:.1f} |"
    )
    if first_edit:
        print(
            f"\nfirst code edit by the session itself: {(first_edit - since).total_seconds() / 60:.1f} minutes in"
        )
    print(
        f"session calls {s['calls']}, session weight {s['weight'] / 1e6:.2f}M (whole transcript, not windowed)"
    )


main()
