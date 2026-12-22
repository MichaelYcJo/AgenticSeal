"""What fills the context of a session that orchestrates a run (#2133). It reads and writes nothing.

usage: python3 -I probe.py <session transcript, .jsonl> <last call, UTC timestamp>

The transcript is the session's own `<session-id>.jsonl`; the agents' transcripts and `.meta.json` files
are read from `<session-id>/subagents/` beside it. Calls after the timestamp are left out.
It prints figures by kind and no line of the transcript. It ends 2 where the
command line does not hold the two arguments and 1 where the transcript holds no model call up to the timestamp.

A model call is counted once per `message.id`; its context is input + cache write + cache read tokens.
The harness writes the messages of each request, so what entered between two calls is known piece by
piece. A step's growth past the previous call's output tokens is split over those pieces by characters,
so the pieces of a call add up to its context.
"""

import collections
import glob
import json
import os
import re
import sys

# The weights the harness's own cost line gives for these models, against an input token; the cache
# writes of a main session are kept for an hour.
WEIGHTS = dict(inp=1.0, cw=2.0, cr=0.05, out=5.0)
OLD_WEIGHTS = dict(inp=1.0, cw=1.25, cr=0.1, out=5.0)
THRESHOLDS = (200, 250, 300, 350, 400)
SHINGLE = 6  # words in a row that make a passage of a hand-back a repeat
USAGE = "usage: probe.py <session transcript, .jsonl> <last call, UTC timestamp>"

START = "session start"
HAND = "hand-back reports"
COMMAND = "command and tool output"
HARNESS = "notifications and reminders"
OWN = "the orchestrator's own output"
SUMMARY = "compaction summary and what it reloads"
PERSON = "the person's messages"

MARK = re.compile(
    r"(?m)^(?=SessionStart:|### Skill: |The following tools just became|Available agent types|"
    r"# MCP Server Instructions|The following skills are available|# Environment|While auto mode|"
    r"\[SYSTEM NOTIF|P(?:ost|re)ToolUse)"
)
RULES = re.compile(
    r"(?:skills|agents|docs|templates)/[\w./-]*\.md|agentic section|plugins/cache"
)
GATES = re.compile(
    r"agentic (?:cost|pr-wait|pr-merge|preflight|pr-body|close)|pr checks|gh run|gh pr|gate"
)
# exempt from root_name: matches the records root inside a transcript's paths, not this repository's root
THREADS = "agentory/threads"
RECORDS = re.compile(
    THREADS
    + r"|/frame/|design\.md|plan\.md|inspection\.md|round-\d|gaps\.md|routing\.md"
)


def text_of(content):
    if isinstance(content, str):
        return content
    out = []
    for x in content or []:
        if isinstance(x, str):
            out.append(x)
        elif isinstance(x, dict):
            out.append(
                x["text"]
                if isinstance(x.get("text"), str)
                else text_of(x.get("content"))
            )
    return "\n".join(out)


def load(path):
    rows = []
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                rows.append(json.loads(line))
            except ValueError:
                continue
    return rows


def context(call):
    u = call["usage"]
    return (
        u["input_tokens"]
        + u["cache_creation_input_tokens"]
        + u["cache_read_input_tokens"]
    )


class Run:
    """The calls, requests and pieces of one session."""

    def __init__(self, path, end):
        self.rows = load(path)
        self.party = {}
        self.said = {}
        for f in glob.glob(path[: -len(".jsonl")] + "/subagents/agent-*.meta.json"):
            name = os.path.basename(f)[len("agent-") : -len(".meta.json")]
            with open(f, encoding="utf-8") as handle:
                self.party[name] = (
                    json.load(handle).get("agentType", "?").split(":")[-1]
                )
        self.agents = path[: -len(".jsonl")] + "/subagents/agent-%s.jsonl"
        self.blobs, self.requests, self.uses, self.results, by = {}, {}, {}, {}, {}
        last = None
        for i, r in enumerate(self.rows):
            kind = r.get("type")
            if kind == "api-request-blob":
                self.blobs[r["hash"]] = r["message"]
            elif kind == "api-request":
                last = r["id"]
                self.requests[last] = dict(r, at=i)
            elif kind == "assistant":
                m = r["message"]
                call = by.setdefault(
                    m["id"],
                    dict(
                        ref=r.get("requestRef"),
                        last=last,
                        blocks=[],
                        at=i,
                        ts=r["timestamp"],
                        model=m["model"],
                    ),
                )
                call["blocks"] += m["content"]
                call["usage"] = m["usage"]
                self.uses.update(
                    {b["id"]: b for b in m["content"] if b["type"] == "tool_use"}
                )
            elif kind == "user" and isinstance(r["message"]["content"], list):
                for b in r["message"]["content"]:
                    if b["type"] == "tool_result":
                        self.results[b["tool_use_id"]] = b
        self.calls = [
            c for c in by.values() if c["model"] != "<synthetic>" and c["ts"] <= end
        ]
        for c in self.calls:
            c["request"] = self.requests[
                c["ref"] if c["ref"] in self.requests else c["last"]
            ]

    def own(self, b):
        if b["type"] in ("thinking", "redacted_thinking"):
            return OWN, "thinking"
        if b["type"] == "text":
            return OWN, "text to the person"
        names = dict(
            Agent="spawn prompts and messages to agents",
            SendMessage="spawn prompts and messages to agents",
        )
        names.update(Bash="shell commands")
        return OWN, names.get(b["name"], "other tool calls, file writes among them")

    def result(self, use):
        b = self.uses.get(use)
        if not b:
            return COMMAND, "other output"
        name = b["name"]
        shell = str(b["input"].get("command") or b["input"].get("file_path") or "")
        if name == "Skill":
            return COMMAND, "plugin rule texts and skills"
        if name not in ("Bash", "Read"):
            return COMMAND, "receipts and tool look-ups"
        if RULES.search(shell) and THREADS not in shell:
            return COMMAND, "plugin rule texts and skills"
        if GATES.search(shell):
            return COMMAND, "CI, gate, cost and pull request output"
        if RECORDS.search(shell):
            return COMMAND, "work item records"
        return COMMAND, "other output"

    def inject(self, t):
        m = re.search(r'<agent-message from="(\w+)"', t)
        if m:
            self.said[t] = m[1]
            return HAND, self.party.get(m[1], "unknown agent")
        if t.startswith("Tool loaded."):
            return COMMAND, "receipts and tool look-ups"
        if t.startswith("This session is being continued"):
            return SUMMARY, "summary"
        if t.startswith("Base directory for this skill"):
            return COMMAND, "plugin rule texts and skills"
        if (
            "<task-notification>" in t[:900]
            or "automated background-task event" in t[:400]
        ):
            return HARNESS, "task notifications"
        if t.startswith("# Environment update"):
            return HARNESS, "environment updates"
        if t.startswith(
            ("<", "[", "Today's date", "The user hasn't heard from you", "Note: ")
        ):
            return HARNESS, "reminders"
        return PERSON, "messages"

    def segments(self, t):
        for x in MARK.split(t):
            if not x.strip():
                continue
            if x.startswith("SessionStart:"):
                yield (START, "the core, as the hook prints it"), x
            elif x.startswith("### Skill:"):
                yield (SUMMARY, "skills reloaded"), x
            elif re.match(r"The following skills are", x):
                yield (START, "list of skills"), x
            elif re.match(r"# MCP|The following tools", x):
                yield (START, "servers' instructions and deferred tools"), x
            elif re.match(r"Available agent|# Environment\n|While auto", x):
                yield (START, "list of agents, environment, mode"), x
            elif re.match(r"P(ost|re)ToolUse", x):
                yield (HARNESS, "hook text"), x
            else:
                yield self.inject(x), x

    def pieces(self, message, start=False):
        """(kind, text, key) for each block of a request's message."""
        content = message["content"]
        for b in (
            [dict(type="text", text=content)] if isinstance(content, str) else content
        ):
            if b["type"] == "text" and message["role"] == "system":
                for kind, x in self.segments(b["text"]):
                    yield kind, x, x
            elif b["type"] == "text" and message["role"] == "assistant":
                yield (OWN, "text to the person"), b["text"], b["text"]
            elif b["type"] == "text":
                kind = self.inject(b["text"])
                if start and kind == (HARNESS, "reminders"):
                    kind = START, "CLAUDE.md, memory, git status"
                yield kind, b["text"], b["text"]
            elif b["type"] == "tool_result":
                yield (
                    self.result(b["tool_use_id"]),
                    text_of(b["content"]),
                    "r" + b["tool_use_id"],
                )
            elif b["type"] in ("thinking", "redacted_thinking"):
                yield self.own(b), "", "t" + str(b.get("signature"))[:80]
            elif b["type"] == "tool_use":
                yield (
                    self.own(b),
                    json.dumps(b["input"], ensure_ascii=False),
                    "u" + b["id"],
                )
            else:
                yield (
                    (START, "servers' instructions and deferred tools"),
                    json.dumps(b, ensure_ascii=False),
                    None,
                )

    def entered(self, before, call):
        """What came into the context between two calls, past the first one's own output."""
        out = []
        for b in before["blocks"]:
            if b["type"] == "tool_use":
                body = (
                    text_of(self.results[b["id"]]["content"])
                    if b["id"] in self.results
                    else ""
                )
                out.append((self.result(b["id"]), body or ".", "r" + b["id"]))
        tail = call["request"]["tail"]
        if (
            call["request"]["keep"] == 0
        ):  # the request was written whole, with no cut: its last turn is new
            said = [
                n
                for n, h in enumerate(tail)
                if h not in self.blobs or self.blobs[h]["role"] == "assistant"
            ]
            tail = tail[said[-1] + 1 :] if said else tail
        for h in tail:
            if h in self.blobs and self.blobs[h]["role"] != "assistant":
                out += [
                    p
                    for p in self.pieces(self.blobs[h])
                    if not str(p[2]).startswith("r")
                ]
        have = "\n".join(p[1] for p in out)
        for r in self.rows[before["at"] : call["request"]["at"]]:
            if r.get("type") == "user":
                c = r["message"]["content"]
                for t in (
                    [c]
                    if isinstance(c, str)
                    else [b["text"] for b in c if b["type"] == "text"]
                ):
                    if t[:150] not in have:
                        out.append((self.inject(t), t, t))
        return out


def spread(tokens, pieces):
    """The pieces with `tokens` split over them by their characters."""
    total = sum(len(p[1]) for p in pieces)
    if not total:
        return [((HARNESS, "not explained"), tokens, 0, None, "")] if tokens else []
    return [(kind, tokens * len(t) / total, len(t), key, t) for kind, t, key in pieces]


def output(run, call):
    """The call's own output as pieces: its thinking by the usage, the rest by characters."""
    u = call["usage"]
    thought = (u.get("output_tokens_details") or {}).get("thinking_tokens") or 0
    said = [b for b in call["blocks"] if b["type"] in ("text", "tool_use")]
    marks = [b for b in call["blocks"] if b["type"] not in ("text", "tool_use")]
    out = []
    for b in marks:
        out.append(
            (
                run.own(b),
                thought / len(marks),
                0,
                "t" + str(b.get("signature"))[:80],
                "",
            )
        )
    if not marks and thought:
        out.append(((OWN, "thinking"), thought, 0, None, ""))
    rest = []
    for b in said:
        body = (
            b["text"]
            if b["type"] == "text"
            else json.dumps(b["input"], ensure_ascii=False)
        )
        rest.append(
            (
                run.own(b),
                body or ".",
                b["text"] if b["type"] == "text" else "u" + b["id"],
            )
        )
    left = u["output_tokens"] - thought
    return out + (
        spread(left, rest) if rest else [((OWN, "thinking"), left, 0, None, "")]
    )


def ledger(run):
    """The pieces each call holds, in the order the request holds them."""
    held, seen, before, stretches = [], {}, None, []
    for call in run.calls:
        size = context(call)
        cut = before is not None and size < context(before) / 2
        if before is None or cut:
            head = call["usage"]["cache_read_input_tokens"]
            held = [((START, "system prompt and tool definitions"), head, 0, None, "")]
            fresh, kept = [], []
            for h in call["request"]["tail"]:
                if h in run.blobs:
                    for kind, t, key in run.pieces(run.blobs[h], start=True):
                        if key in seen:
                            kept.append(seen[key])
                        else:
                            fresh.append((kind, t, key))
            left = size - head - sum(p[1] for p in kept)
            held += spread(left, fresh) + kept
            stretches.append(
                dict(
                    first=call,
                    calls=0,
                    kept=sum(p[1] for p in kept),
                    fresh=left,
                    chars=sum(len(p[1]) for p in fresh),
                )
            )
        else:
            grown = size - context(before) - before["usage"]["output_tokens"]
            held = held + output(run, before) + spread(grown, run.entered(before, call))
        for p in held:
            if p[3]:
                seen[p[3]] = p
        stretches[-1]["calls"] += 1
        stretches[-1]["last"] = call
        call["held"] = held
        call["stretch"] = len(stretches)
        before = call
    return stretches


def price(run, weights):
    """Priced tokens by kind: each held piece at the cache's weight, each output piece at its own."""
    cost = collections.Counter()
    for call in run.calls:
        read = call["usage"]["cache_read_input_tokens"]
        at = 0.0
        for kind, tokens, *_ in call["held"]:
            hit = max(0.0, min(tokens, read - at))
            cost[kind] += hit * weights["cr"] + (tokens - hit) * weights["cw"]
            at += tokens
        for kind, tokens, *_ in output(run, call):
            cost[kind] += tokens * weights["out"]
    return cost


def words(t):
    return re.findall(r"[\w#./-]+", t)


def repeats(run):
    """For each hand-back, the share of its words that stood in a `Write`, `Edit` or `Bash` call of the agent."""
    share = {}
    for t, agent in run.said.items():
        body = words(t)
        wrote = set()
        if os.path.exists(run.agents % agent):
            for r in load(run.agents % agent):
                if r.get("type") == "assistant":
                    for b in r["message"]["content"]:
                        if b["type"] == "tool_use" and b["name"] in (
                            "Write",
                            "Edit",
                            "Bash",
                        ):
                            for v in b["input"].values():
                                w = words(v) if isinstance(v, str) else []
                                wrote.update(
                                    tuple(w[i : i + SHINGLE])
                                    for i in range(len(w) - SHINGLE + 1)
                                )
        hit = [False] * len(body)
        for i in range(len(body) - SHINGLE + 1):
            if tuple(body[i : i + SHINGLE]) in wrote:
                hit[i : i + SHINGLE] = [True] * SHINGLE
        share[t] = sum(hit) / max(1, len(body))
    return share


def compact_at(run, limit, floor, head, summary):
    """The run's growth replayed with the context cut to `floor` at `limit`: context summed, priced, cuts."""
    total = priced = cuts = 0
    size, before = context(run.calls[0]), None
    for call in run.calls:
        if before is not None:
            same = call["stretch"] == before["stretch"]
            grown = context(call) - context(before) if same else 0
            size += grown
            if size >= limit:
                cuts += 1
                priced += (
                    size * WEIGHTS["cr"]
                    + summary * WEIGHTS["out"]
                    + (floor - head) * WEIGHTS["cw"]
                )
                size, grown = floor, 0
            priced += (size - grown) * WEIGHTS["cr"] + grown * WEIGHTS["cw"]
        total += size
        before = call
    return total, priced, cuts


def main(argv):
    if len(argv) != 3:
        print(USAGE, file=sys.stderr)
        return 2
    run = Run(argv[1], argv[2])
    if not run.calls:
        print("no model call up to " + argv[2], file=sys.stderr)
        return 1
    stretches = ledger(run)
    total = sum(context(c) for c in run.calls)
    use = collections.Counter()
    for c in run.calls:
        for k in (
            "input_tokens",
            "cache_creation_input_tokens",
            "cache_read_input_tokens",
            "output_tokens",
        ):
            use[k] += c["usage"][k]
    print(
        "window",
        run.calls[0]["ts"],
        run.calls[-1]["ts"],
        "calls",
        len(run.calls),
        "context summed",
        total,
    )
    print("largest", max(context(c) for c in run.calls), dict(use))
    for w, name in ((WEIGHTS, "harness"), (OLD_WEIGHTS, "earlier measures")):
        p = (
            use["input_tokens"]
            + use["cache_creation_input_tokens"] * w["cw"]
            + use["cache_read_input_tokens"] * w["cr"]
        )
        print(
            "priced at the",
            name,
            "weights",
            round(p + use["output_tokens"] * w["out"]),
            "of it output",
            round(use["output_tokens"] * w["out"]),
            "read",
            round(use["cache_read_input_tokens"] * w["cr"]),
            "write",
            round(use["cache_creation_input_tokens"] * w["cw"]),
        )
    for n, s in enumerate(stretches, 1):
        print(
            "stretch",
            n,
            s["first"]["ts"],
            "calls",
            s["calls"],
            "first context",
            context(s["first"]),
            "last",
            context(s["last"]),
            "kept pieces",
            round(s["kept"]),
            "fresh",
            round(s["fresh"]),
            "chars",
            s["chars"],
            "rate %.3f" % (s["fresh"] / s["chars"]),
        )

    summed, flat, came, count = (collections.Counter() for _ in range(4))
    by_stretch = collections.defaultdict(collections.Counter)
    seen, chars_in, tokens_in = set(), 0, 0
    for c in run.calls:
        for p in c["held"]:
            summed[p[0]] += p[1]
            by_stretch[c["stretch"]][p[0]] += p[1]
            ident = id(p)
            if ident not in seen:
                seen.add(ident)
                came[p[0]] += p[1]
                count[p[0]] += 1
                if p[2] and p[0][0] != OWN:
                    chars_in += p[2]
                    tokens_in += p[1]
    rate = tokens_in / chars_in
    for c in run.calls:
        for p in c["held"]:
            flat[p[0]] += p[2] * rate if p[2] and p[0][0] != OWN else p[1]
    print(
        "sum of the split",
        round(sum(summed.values())),
        "against usage",
        total,
        f"difference {100 * (sum(summed.values()) / total - 1):.4f} %",
    )
    print(
        f"tokens per character of what entered {rate:.3f}; the split at that one rate"
        f" sums to {100 * sum(flat.values()) / total:.1f} % of usage"
    )
    cost, old = price(run, WEIGHTS), price(run, OLD_WEIGHTS)
    whole = sum(cost.values())
    print("priced by the pieces", round(whole), round(sum(old.values())))
    groups = collections.defaultdict(list)
    for k in set(summed) | set(cost):
        groups[k[0]].append(k)

    def line(name, ks):
        a, b, f = (sum(x[k] for k in ks) for x in (summed, cost, flat))
        parts = " ".join(
            f"{100 * sum(by_stretch[n][k] for k in ks) / sum(by_stretch[n].values()):5.1f}"
            for n in sorted(by_stretch)
        )
        pieces = sum(count[k] for k in ks)
        entered = int(sum(came[k] for k in ks))
        print(
            f"{name:<52} {pieces:4d} {entered:8d} {a / 1e6:7.2f} M {100 * a / total:5.1f} %"
            f" | one rate {100 * f / sum(flat.values()):5.1f} % | stretches {parts}"
            f" | priced {b / 1e3:6.0f} k {100 * b / whole:5.1f} %"
            f" | old weights {100 * sum(old[k] for k in ks) / sum(old.values()):5.1f} %"
        )

    print("kind | pieces | tokens entered | context summed | share")
    for g in sorted(groups, key=lambda g: -sum(summed[k] for k in groups[g])):
        line(g.upper(), groups[g])
        for k in sorted(groups[g], key=lambda k: -summed[k]):
            line("   " + k[1], [k])

    share = repeats(run)
    rep, repcost, reptok = (
        collections.Counter(),
        collections.Counter(),
        collections.Counter(),
    )
    seen = set()
    for c in run.calls:
        read, at = c["usage"]["cache_read_input_tokens"], 0.0
        for p in c["held"]:
            if p[0][0] == HAND:
                s = share.get(p[4], 0)
                rep[p[0][1]] += p[1] * s
                hit = max(0.0, min(p[1], read - at))
                repcost[p[0][1]] += s * (
                    hit * WEIGHTS["cr"] + (p[1] - hit) * WEIGHTS["cw"]
                )
                if p[3] not in seen:
                    seen.add(p[3])
                    reptok[p[0][1]] += p[1] * s
            at += p[1]
    print("hand-back passages the agent had already written in a tool call")
    for k in sorted(rep, key=lambda k: -rep[k]):
        print(
            f"   {k:<12} entered {int(reptok[k]):6d} context {rep[k] / 1e6:6.2f} M"
            f" {100 * rep[k] / total:.2f} % priced {repcost[k] / 1e3:5.0f} k"
            f" {100 * repcost[k] / whole:.2f} %"
        )
    print(
        f"   all context {sum(rep.values()) / 1e6:.2f} M"
        f" {100 * sum(rep.values()) / total:.2f} %"
        f" priced {sum(repcost.values()) / 1e3:.0f} k"
        f" {100 * sum(repcost.values()) / whole:.2f} %"
    )

    floors = [context(s["first"]) for s in stretches[1:]]
    if floors:
        floor = sum(floors) / len(floors)
        summary = sum(
            p[1]
            for s in stretches[1:]
            for p in s["first"]["held"]
            if p[0] == (SUMMARY, "summary")
        ) / len(floors)
        # the replay has the run's own cuts at the size it was cut at, so both sides share the model
        real = min(context(s["last"]) for s in stretches[:-1])
        head = stretches[-1]["first"]["usage"]["cache_read_input_tokens"]
        base = compact_at(run, real, floor, head, summary)
        print(
            f"replayed cut at {int(real)} to {int(floor)}, summary {int(summary)} tokens:"
            f" context {base[0] / 1e6:.1f} M priced input side {base[1] / 1e6:.2f} M"
            f" cuts {base[2]}"
        )
        for t in THRESHOLDS:
            x = compact_at(run, t * 1000, floor, head, summary)
            print(
                f"   cut at {t} k: cuts {x[2]} context {x[0] / 1e6:.1f} M"
                f" saved {100 * (1 - x[0] / base[0]):.1f} %"
                f" priced saved {(base[1] - x[1]) / 1e3:.0f} k"
                f" {100 * (base[1] - x[1]) / whole:.1f} % of the window's priced"
            )
    for t in THRESHOLDS:
        over = [context(c) for c in run.calls if context(c) > t * 1000]
        print(
            "calls above",
            t,
            "k",
            len(over),
            "their share of the context %.1f %%" % (100 * sum(over) / total),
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
    sys.exit(main(sys.argv))
