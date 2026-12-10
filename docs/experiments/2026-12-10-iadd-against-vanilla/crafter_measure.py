"""measure.py <run-dir>...: the A/B measures of #1917 from each run's crafter sub-agent transcripts.

For each run, the session id is read from <run-dir>/run.json and its transcripts are found
under ~/.claude/projects/*/<session id>/subagents/. A crafter spawn is a sub-agent whose
meta.json names agentType agentic:crafter. Weights: input 1, output 5, cache write 1.25,
cache read 0.1. A call is one assistant message id; its usage is the last one recorded.
"""

import glob
import json
import os
import statistics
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


def ctx(u):
    return sum(
        u.get(k) or 0
        for k in (
            "input_tokens",
            "cache_creation_input_tokens",
            "cache_read_input_tokens",
        )
    )


def spawn(path):
    calls, by_id, held, held_reads, h3, refused = [], {}, 0, 0, 0, 0
    for line in _lines(path):
        try:
            e = json.loads(line)
        except Exception:
            continue
        att = e.get("attachment") or {}
        if att.get("type") == "hook_additional_context" and any(
            "Reads in a row" in c for c in att.get("content") or []
        ):
            h3 += 1
        m = e.get("message")
        if not isinstance(m, dict):
            continue
        if m.get("role") == "assistant" and m.get("usage") and m.get("id"):
            if m["id"] not in by_id:
                by_id[m["id"]] = dict(u=m["usage"], tools=[])
                calls.append(by_id[m["id"]])
            by_id[m["id"]]["u"] = m["usage"]
            for b in m.get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    by_id[m["id"]]["tools"].append(b)
                    cmd = json.dumps(b.get("input") or {})
                    if "agentic-held" in cmd:
                        held_reads += 1
        elif m.get("role") == "user" and isinstance(m.get("content"), list):
            for b in m["content"]:
                if isinstance(b, dict) and b.get("type") == "tool_result":
                    c = b.get("content")
                    t = (
                        c
                        if isinstance(c, str)
                        else "".join(
                            x.get("text", "") for x in c or [] if isinstance(x, dict)
                        )
                    )
                    if t.startswith("Output held:"):
                        held += 1
                    if (
                        b.get("is_error")
                        and "permission" in t.lower()
                        and "agentic-held" in t
                    ):
                        refused += 1
    tooled = [c for c in calls if c["tools"]]
    return dict(
        calls=len(calls),
        weight=sum(sum((c["u"].get(k) or 0) * v for k, v in W.items()) for c in calls),
        cache_read=sum(
            (c["u"].get("cache_read_input_tokens") or 0) * 0.1 for c in calls
        ),
        cache_write=sum(
            (c["u"].get("cache_creation_input_tokens") or 0) * 1.25 for c in calls
        ),
        output=sum((c["u"].get("output_tokens") or 0) * 5 for c in calls),
        med=statistics.median(ctx(c["u"]) for c in calls) if calls else 0,
        first=ctx(calls[0]["u"]) if calls else 0,
        multi=sum(1 for c in tooled if len(c["tools"]) > 1) / max(1, len(tooled)),
        held=held,
        held_reads=held_reads,
        h3=h3,
        refused=refused,
    )


def run(d):
    sid = _json(os.path.join(d, "run.json")).get("session_id")
    cost = _json(os.path.join(d, "run.json")).get("total_cost_usd")
    out = []
    if os.path.exists(os.path.join(d, "vanilla")):
        return (
            sid,
            cost,
            [
                spawn(f)
                for f in glob.glob(
                    os.path.expanduser(f"~/.claude/projects/*/{sid}.jsonl")
                )
            ],
        )
    for f in sorted(
        glob.glob(os.path.expanduser(f"~/.claude/projects/*/{sid}/subagents/*.jsonl"))
    ):
        try:
            t = _json(f[:-6] + ".meta.json").get("agentType") or ""
        except Exception:
            t = ""
        if t == "agentic:crafter":
            out.append(spawn(f))
    return sid, cost, out


print(
    "| Run | Session | Spawns | Calls | Median context per call | Crafter weight | Cache read | Cache write | Output | First call | Calls with 2+ tools | Held results | Reads of held files | Reads lines | Held reads refused | Session cost (USD) |"
)
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for d in sys.argv[1:]:
    sid, cost, sp = run(d)
    if not sp:
        print(
            f"| {os.path.basename(d)} | `{sid[:8]}` | 0 | | | | | | | | | | | | | {cost:.2f} |"
        )
        continue

    def s(k, sp=sp):
        return sum(x[k] for x in sp)

    print(
        f"| {os.path.basename(d).upper()} | `{sid[:8]}` | {len(sp)} | {s('calls')} | "
        f"{' / '.join(f'{x["med"]:,.0f}' for x in sp)} | {s('weight'):,.0f} | "
        f"{s('cache_read'):,.0f} | {s('cache_write'):,.0f} | {s('output'):,.0f} | "
        f"{' / '.join(f'{x["first"]:,}' for x in sp)} | "
        f"{statistics.mean(x['multi'] for x in sp):.1%} | {s('held')} | {s('held_reads')} | {s('h3')} | {s('refused')} | {cost:.2f} |"
    )
