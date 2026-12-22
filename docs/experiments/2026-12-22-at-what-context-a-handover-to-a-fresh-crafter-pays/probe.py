"""Read-only probe for #2114: what a crafter's context costs per model call, and what a
handover to a fresh crafter past a threshold would have cost and saved.

usage: python3 -I probe.py <transcripts directory> <oldest mtime, epoch seconds> <work item directory name>...

<transcripts directory> holds `<session-id>/subagents/agent-<id>.jsonl` with a `.meta.json` beside each.
A transcript is taken where its `.meta.json` names an `agentic:` agent type, its file is not older than
the mtime given, and its first prompt names one of the work items in its first 600 characters.
A model call is counted once per `message.id`; its context is input + cache write + cache read tokens.
It prints no table and ends 2 where an argument is missing or the mtime is no number, and 1 where a work
item has no transcript or no crafter's call was found, naming which.
"""

import collections
import glob
import json
import os
import re
import statistics
import sys

WEIGHTS = dict(
    inp=1.0, cc=1.25, cr=0.1, out=5.0
)  # price of a token of each kind against an input token
THRESHOLDS = (175, 200, 225, 250, 275, 300, 325)
GRACE = 2  # calls from the notice to the hand-back in the variant that does not wait for a commit
USAGE = "usage: probe.py <transcripts directory> <oldest mtime, epoch seconds> <work item directory name>..."


def _text_of(content):
    if isinstance(content, str):
        return content
    out = []
    for x in content or []:
        if isinstance(x, str):
            out.append(x)
        elif isinstance(x, dict) and x.get("type") == "text":
            out.append(x.get("text", ""))
        elif isinstance(x, dict) and x.get("type") == "tool_result":
            out.append(_text_of(x.get("content")))
    return "\n".join(out)


def _load(path):
    """The transcript's events in order: ('call', dict) once per message id, ('prompt', text)."""
    calls, events = {}, []
    with open(path, encoding="utf-8", errors="replace") as handle:
        lines = handle.readlines()
    for line in lines:
        try:
            d = json.loads(line)
        except ValueError:
            continue
        m = d.get("message") or {}
        if d.get("type") == "assistant":
            mid = m.get("id")
            if mid not in calls:
                calls[mid] = dict(ctx=0, inp=0, cc=0, cr=0, out=0, tools=[])
                events.append(("call", calls[mid]))
            c, u = calls[mid], m.get("usage") or {}
            inp, cc, cr = (
                u.get(k) or 0
                for k in (
                    "input_tokens",
                    "cache_creation_input_tokens",
                    "cache_read_input_tokens",
                )
            )
            if inp + cc + cr >= c["ctx"]:
                c.update(ctx=inp + cc + cr, inp=inp, cc=cc, cr=cr)
            c["out"] = max(c["out"], u.get("output_tokens") or 0)
            for b in m.get("content") or []:
                if b.get("type") == "tool_use":
                    c["tools"].append((b["name"], b.get("input") or {}))
        elif d.get("type") == "user":
            content = m.get("content")
            if isinstance(content, str) or not any(
                isinstance(x, dict) and x.get("type") == "tool_result"
                for x in content or []
            ):
                events.append(("prompt", _text_of(content)))
    return events


def _priced(c):
    return sum(WEIGHTS[k] * c[k] for k in WEIGHTS)


def _is_commit(c):
    """A call whose Bash command runs `git commit`, options before `commit` among
    them, in a command that makes no repository with `git init`, as a probe's
    repository is made."""
    arg = r"""(?:"[^"]*"|'[^']*'|\S)+"""
    git = rf"(?:^|[\s;&|(/])git(?:\s+(?:(?:-[Cc]|--git-dir|--work-tree)\s+{arg}|-\S+))*\s+"
    return any(
        n == "Bash"
        and re.search(git + r"commit(?![-\w])", i.get("command", ""))
        and not re.search(git + r"init(?![-\w])", i.get("command", ""))
        for n, i in c["tools"]
    )


def _is_edit(c):
    return any(n in ("Edit", "Write", "NotebookEdit") for n, _ in c["tools"])


def _agents_of(root, oldest, items):
    best = {}
    for f in glob.glob(
        os.path.join(glob.escape(root), "*", "subagents", "agent-*.jsonl")
    ):
        b = os.path.basename(f)
        if b not in best or os.path.getsize(f) > os.path.getsize(best[b]):
            best[b] = f
    found = []
    for b, f in sorted(best.items()):
        if os.path.getmtime(f) < oldest:
            continue
        try:
            with open(f[:-6] + ".meta.json", encoding="utf-8") as handle:
                kind = json.load(handle).get("agentType") or ""
        except (OSError, ValueError):
            kind = ""
        if not kind.startswith("agentic:"):
            continue
        events = _load(f)
        first = next((x[1] for x in events if x[0] == "prompt"), "")
        item = next((k for k in items if k.split("-", 1)[1] in first[:600]), None)
        if item is None:
            continue
        calls, compacted, fix, n = [], set(), None, 0
        for kind_, x in events:
            if kind_ == "prompt":
                if "continued from a previous conversation" in x[:500]:
                    compacted.add(n)
                elif re.search(r"[Ff]ix pass", x[:500]) and fix is None and n:
                    fix = n
            else:
                calls.append(x)
                n += 1
        if not calls:
            continue
        found.append(
            dict(
                party=kind.split(":")[1],
                item=item.split("-")[0],
                agent=b[6:14],
                calls=calls,
                compacted=compacted,
                fix=fix,
            )
        )
    return found


def _simulate(crafters, t, at_commit, start):
    """Context summed and priced tokens as run and as simulated, the handovers, and the calls left after each."""
    b_ctx, b_sum, b_priced = start
    run = sim = p_run = p_sim = 0.0
    left, largest, hit = [], 0, set()
    for a in crafters:
        off, noticed = 0, None
        for i, c in enumerate(a["calls"]):
            if i in a["compacted"]:
                # the run's own compaction: the simulated crafter follows the run from here
                off, noticed = 0, None
            eff = max(c["ctx"] - off, min(c["ctx"], b_ctx)) if off else c["ctx"]
            run += c["ctx"]
            sim += eff
            p_run += _priced(c)
            p_sim += _priced(c) - WEIGHTS["cr"] * (c["ctx"] - eff)
            largest = max(largest, eff)
            if eff <= t * 1000:
                noticed = None if at_commit else noticed
            elif noticed is None:
                noticed = i
            due = noticed is not None and (
                (i > noticed and _is_commit(c)) if at_commit else i >= noticed + GRACE
            )
            if due and eff > t * 1000 and i + 1 < len(a["calls"]):
                left.append(len(a["calls"]) - 1 - i)
                hit.add(a["agent"])
                off, noticed = c["ctx"] - b_ctx, None
                sim += b_sum
                p_sim += b_priced
    return run, sim, p_run, p_sim, left, largest, len(hit)


def main(argv):
    if len(argv) < 3:
        print(f"missing argument. {USAGE}", file=sys.stderr)
        return 2
    root, items = argv[0], argv[2:]
    try:
        oldest = float(argv[1])
    except ValueError:
        print(f"the oldest mtime {argv[1]!r} is no number. {USAGE}", file=sys.stderr)
        return 2
    agents = _agents_of(root, oldest, items)
    lacking = [k for k in items if k.split("-")[0] not in {a["item"] for a in agents}]
    if lacking:
        print(f"no transcript under {root} names {', '.join(lacking)}", file=sys.stderr)
        return 1
    crafters = [a for a in agents if a["party"] == "crafter"]
    if not crafters:
        print(
            f"no crafter's transcript under {root} names the work items",
            file=sys.stderr,
        )
        return 1
    every = [c for a in agents for c in a["calls"]]
    theirs = [c for a in crafters for c in a["calls"]]
    print(
        "F1 agents",
        len(agents),
        dict(collections.Counter(a["party"] for a in agents)),
        "calls",
        len(every),
        "context summed",
        sum(c["ctx"] for c in every),
    )
    print(
        "   crafters: calls",
        len(theirs),
        "context summed",
        sum(c["ctx"] for c in theirs),
        "priced",
        round(sum(_priced(c) for c in theirs)),
    )
    parts = {k: WEIGHTS[k] * sum(c[k] for c in theirs) for k in WEIGHTS}
    print(
        "   priced by kind:",
        {
            k: f"{v / 1e6:.2f} M ({100 * v / sum(parts.values()):.0f} %)"
            for k, v in parts.items()
        },
    )
    print(
        "\nF2 per crafter\n| item | agent | calls | first call | call 10 | first Edit or Write: call, context, context summed before, priced before | first commit: call, context | largest | context summed | half of it is in calls above | compaction: call, before, after, cache write | fix pass from call |"
    )
    starts = []
    for a in crafters:
        cs = a["calls"]
        fe = next((i for i, c in enumerate(cs) if _is_edit(c)), None)
        fc = next((i for i, c in enumerate(cs) if _is_commit(c)), None)
        total, acc, half = sum(c["ctx"] for c in cs), 0, 0
        for c in sorted(cs, key=lambda c: c["ctx"]):
            acc += c["ctx"]
            if acc >= total / 2:
                half = c["ctx"]
                break
        e = (
            "none"
            if fe is None
            else f"{fe + 1}, {cs[fe]['ctx']}, {sum(c['ctx'] for c in cs[:fe])}, {sum(_priced(c) for c in cs[:fe]):.0f}"
        )
        if fe is not None and (fc is None or fe < fc):
            starts.append(
                (
                    cs[fe]["ctx"],
                    sum(c["ctx"] for c in cs[:fe]),
                    sum(_priced(c) for c in cs[:fe]),
                    fe,
                )
            )
        comp = (
            "; ".join(
                f"{i + 1}, {cs[i - 1]['ctx']}, {cs[i]['ctx']}, {cs[i]['cc']}"
                for i in sorted(a["compacted"])
                if 0 < i < len(cs)
            )
            or "none"
        )
        tenth = cs[9]["ctx"] if len(cs) > 9 else "none"
        first_commit = "none" if fc is None else f"{fc + 1}, {cs[fc]['ctx']}"
        print(
            f"| {a['item']} | {a['agent']} | {len(cs)} | {cs[0]['ctx']} | {tenth} | {e} | {first_commit} | {max(c['ctx'] for c in cs)} | {total} | {half} | {comp} | {a['fix'] + 1 if a['fix'] else 'none'} |"
        )
    tenths = [a["calls"][9]["ctx"] for a in crafters if len(a["calls"]) > 9]
    if tenths:
        print(
            "   call 10 context: median",
            statistics.median(tenths),
            "range",
            min(tenths),
            max(tenths),
        )
    if not starts:
        print(
            "   starts taken (an Edit or Write before the first commit): 0, so no handover is simulated"
        )
        return 0
    med = tuple(statistics.median(s[i] for s in starts) for i in range(3))
    low = min(starts, key=lambda s: s[1])[:3]
    print(
        f"   starts taken (an Edit or Write before the first commit): {len(starts)}; median context {med[0]}, context summed {med[1]}, priced {med[2]:.0f}, calls {statistics.median(s[3] for s in starts)}; lowest {low[0]}, {low[1]}, {low[2]:.0f}"
    )
    print(
        "\nF3 share of the context summed in calls above T\n| T k | agents past T | their calls above | share | crafters past T | their calls above | share |"
    )
    for t in (100, 125, 150, 175, 200, 225, 250, 300, 350):
        row = []
        for group, cs in ((agents, every), (crafters, theirs)):
            over = [c for c in cs if c["ctx"] > t * 1000]
            row += [
                sum(1 for a in group if any(c["ctx"] > t * 1000 for c in a["calls"])),
                len(over),
                f"{100 * sum(c['ctx'] for c in over) / sum(c['ctx'] for c in cs):.1f} %",
            ]
        print(f"| {t} | " + " | ".join(str(x) for x in row) + " |")
    for name, at_commit, start in (
        ("F4 hand-back at the next commit, median start", True, med),
        ("F5 hand-back at the next commit, lowest start", True, low),
        (f"F6 hand-back {GRACE} calls after the notice, median start", False, med),
        (f"F7 hand-back {GRACE} calls after the notice, lowest start", False, low),
    ):
        print(
            f"\n{name}\n| T k | handovers (crafters) | calls left after each | context summed saved | priced tokens saved | largest context k |"
        )
        for t in THRESHOLDS:
            run, sim, p_run, p_sim, left, largest, hit = _simulate(
                crafters, t, at_commit, start
            )
            print(
                f"| {t} | {len(left)} ({hit}) | {left} | {(run - sim) / 1e6:+.2f} M ({100 * (run - sim) / run:+.1f} %) | {(p_run - p_sim) / 1e6:+.2f} M ({100 * (p_run - p_sim) / p_run:+.1f} %) | {largest / 1000:.0f} |"
            )
    return 0


if __name__ == "__main__":
    for name, errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        stream = getattr(sys, name, None)
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors=errors)
    sys.exit(main(sys.argv[1:]))
