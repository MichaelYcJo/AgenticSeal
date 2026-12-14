"""active.py <label>=<transcript> ...: where each transcript's wall time went.
model  : from a tool result or prompt to the next assistant message (the model thinking and writing)
tests  : tool calls running tests or the typecheck, use to result (includes waiting for the machine's slots)
waits  : tool calls that poll or sleep, and each spawn of a sub-agent, use to result;
         a sub-agent's own time is read from its own transcript
tools  : every other tool call, use to result
Parallel tool calls in one message are counted by their longest."""

import collections
import datetime
import json
import re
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


def T(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def kind(name, inp):
    c = inp.get("command", "") if isinstance(inp, dict) else ""
    if name == "Bash":
        if re.search(r"\bsleep\b|until |while .*do", c) and not re.search(
            r"<<\s*'?EOF", c
        ):
            return "waits"
        if re.search(
            r"test-in-electron|vitest|pnpm .*test|tests-reading|typecheck|tsc\b|scripts/gate|agentic gate|mutat",
            c,
        ):
            return "tests"
    if name in ("Monitor", "TaskStop", "Agent", "Task"):
        return "waits"
    return "tools"


print(
    "| Run | Wall | Model | Tests | Waits | Other tools | Idle (waiting on background work) | Model + other tools |"
)
print("|---|---|---|---|---|---|---|---|")
tot = collections.Counter()
for arg in sys.argv[1:]:
    lab, path = arg.split("=", 1)
    ev = []
    for line in _lines(path):
        try:
            e = json.loads(line)
        except Exception:
            continue
        if not e.get("timestamp"):
            continue
        ev.append(e)
    ev.sort(key=lambda e: e["timestamp"])
    uses = {}
    res = {}
    prev_input = None
    last_asst = None
    model = 0.0
    for e in ev:
        m = e.get("message") or {}
        t = T(e["timestamp"])
        if (
            m.get("role") == "user"
            and prev_input is not None
            and last_asst is not None
            and last_asst > prev_input
        ):
            model += (last_asst - prev_input).total_seconds()
            last_asst = None
        if m.get("role") == "assistant":
            last_asst = t
            for b in m.get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    uses[b["id"]] = (
                        t,
                        m.get("id"),
                        kind(b["name"], b.get("input") or {}),
                    )
        elif m.get("role") == "user":
            prev_input = t
            if isinstance(m.get("content"), list):
                for b in m["content"]:
                    if isinstance(b, dict) and b.get("type") == "tool_result":
                        res[b.get("tool_use_id")] = t
    if prev_input is not None and last_asst is not None and last_asst > prev_input:
        model += (last_asst - prev_input).total_seconds()
    per_msg = collections.defaultdict(dict)
    for tid, (t0, mid, k) in uses.items():
        if tid in res:
            d = (res[tid] - t0).total_seconds()
            per_msg[mid][k] = max(per_msg[mid].get(k, 0), d)
    c = collections.Counter()
    for ks in per_msg.values():
        k = max(ks, key=ks.get)
        c[k] += ks[k]
    wall = (T(ev[-1]["timestamp"]) - T(ev[0]["timestamp"])).total_seconds()

    def m_(s):
        return f"{s / 60:.1f}"

    print(
        f"| {lab} | {m_(wall)} | {m_(model)} | {m_(c['tests'])} | {m_(c['waits'])} | {m_(c['tools'])} | {m_(max(0, wall - model - c['tests'] - c['waits'] - c['tools']))} | {m_(model + c['tools'])} |"
    )
