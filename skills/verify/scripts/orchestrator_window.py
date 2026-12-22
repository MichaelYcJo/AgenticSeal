"""orchestrator_window — which calls of an orchestrating session belong to one
work item, and what they cost.

`session_cost.py --work-item <dir>` reads a work item's agents from their own
transcripts. The session that spawned them is measured here, from its own
transcript, so the reading holds the orchestrator beside its agents.

**The session is found through a segment.** A segment transcript stands under
`<projects>/<project>/<session>/subagents/`, so the session's transcript is
`<session>.jsonl` beside that `<session>` directory.

**The window runs from the first model call naming the work item to the last.**
It opens at the model call whose message holds the session's first `Agent` call
whose input names the work item's directory or branch, and closes at the model
call whose message holds the session's last paired call, of any tool, whose
input names one of them. Every model call between the two, both included, is
the window's, whatever it names. A model call is one assistant message whose
context, the input side of its usage, is above zero: a harness writes a
message of zeros for a refused request.

**No window is divided among work items.** Each other work item an `Agent`
call inside the window names is listed on the block's last line, and what
share of the figures is this work item's is the judgment of whoever reads
them.

A block names the session's transcript by its file name and carries no path,
no prompt, no command text and no description of a spawn. No line of it takes
the `# <file name>.jsonl` form a posted segment is named in. The transcript is
only read.

The reader takes `session_cost.py#meter` as an argument, the names of the meter
it reads with, so one set of rules reads a segment and a session.

Standard library only.
"""

import datetime as dt
import json
import os

# What a figure with nothing to count prints as.
DASH = "—"


def session_of(segment, root):
    """The session transcript of SEGMENT, a transcript under ROOT's
    `<project>/<session>/subagents/`, or None where no directory above it
    below ROOT is named `subagents`."""
    parts = os.path.relpath(segment, root).split(os.sep)
    if "subagents" not in parts[:-1]:
        return None
    above = parts[: parts.index("subagents")]
    return os.path.join(root, *above) + ".jsonl" if above else None


def names(value, meter, keys):
    """Whether any string of a tool's input VALUE names one of KEYS as a whole
    token. Each string is read by itself: in a JSON dump of the input, a
    newline is the two characters `\\n`, and the `n` would join a key that
    opens a line."""
    if isinstance(value, str):
        return any(meter.names_key(value, key) for key in keys)
    if isinstance(value, dict):
        value = list(value.values())
    if isinstance(value, list):
        return any(names(item, meter, keys) for item in value)
    return False


def messages_of(path, meter):
    """The messages of the transcript at PATH, in the order each first
    appears, keyed as `meter.load` keys them, and the ids of the calls that
    got a result. Raises `OSError` where the file cannot be opened.

    A row with no `timestamp` is left out, as `meter.load` leaves it: a
    harness also writes rows that hold a request it sent, with the messages
    of the conversation so far and their calls, and no stamp."""
    fields = {*meter.CONTEXT_FIELDS, *(source for _, source in meter.FIELDS)}
    messages, answered = {}, set()
    with open(path, encoding="utf-8", errors="replace") as handle:
        for number, line in enumerate(handle):
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict):
                continue
            message = row.get("message")
            if not row.get("timestamp") or not isinstance(message, dict):
                continue
            key = meter.message_key(message, row, number)
            held = messages.setdefault(
                key, {"key": key, "stamp": None, "usage": {}, "calls": []}
            )
            if held["stamp"] is None:
                held["stamp"] = row["timestamp"]
            usage = message.get("usage")
            if isinstance(usage, dict):
                # The largest value each field reaches across a message's
                # rows, as `token_totals` keeps it.
                for field in fields:
                    held["usage"][field] = max(
                        held["usage"].get(field, 0), meter.count(usage.get(field))
                    )
            content = message.get("content")
            if not isinstance(content, list):
                continue
            for block in content:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "tool_use":
                    held["calls"].append(block)
                elif block.get("type") == "tool_result":
                    if isinstance(block.get("tool_use_id"), str):
                        answered.add(block["tool_use_id"])
    return list(messages.values()), answered


def context_of(message, meter):
    return sum(message["usage"].get(field, 0) for field in meter.CONTEXT_FIELDS)


def bounds(messages, answered, meter, keys):
    """`(first, last)` positions in MESSAGES of the window of the work item
    KEYS name, or None where no `Agent` call names it."""
    first = last = None
    for at, message in enumerate(messages):
        for block in message["calls"]:
            if not names(block.get("input"), meter, keys):
                continue
            if first is None and block.get("name") in meter.DELEGATING:
                first = at
            call = block.get("id")
            if isinstance(call, str) and call in answered:
                last = at
    if first is None:
        return None
    return first, first if last is None else max(first, last)


def number(value):
    return DASH if value is None else f"{value:,}"


def stamp(meter, value):
    when = meter.parse_time(value)
    return when.astimezone(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ") if when else DASH


def figures(path, meter, keys, others):
    """The window of one session, or why there is none: `{"unread": True}`
    where the transcript cannot be opened, `{"unnamed": True}` where it holds
    no `Agent` call naming the work item."""
    try:
        messages, answered = messages_of(path, meter)
        calls, _ = meter.load(path)
    except OSError:
        return {"unread": True}
    found = bounds(messages, answered, meter, keys)
    if found is None:
        return {"unnamed": True}
    window = messages[found[0] : found[1] + 1]
    model = [m for m in window if context_of(m, meter) > 0]
    held = {m["key"] for m in window}
    turns = [(m["stamp"], context_of(m, meter)) for m in window if m["calls"]]
    contexts = [context_of(m, meter) for m in model]
    spawned = [
        block.get("input")
        for message in window
        for block in message["calls"]
        if block.get("name") in meter.DELEGATING
    ]
    return {
        "opened": meter.parse_time(model[0]["stamp"]) if model else None,
        "first": stamp(meter, model[0]["stamp"]) if model else DASH,
        "last": stamp(meter, model[-1]["stamp"]) if model else DASH,
        "count": len(model) or None,
        "at_spawn": (context_of(window[0], meter) or None),
        "mean": sum(contexts) // len(contexts) if contexts else None,
        "largest": max(contexts, default=None),
        "tokens": {
            field: sum(m["usage"].get(source, 0) for m in model)
            for field, source in meter.FIELDS
        }
        if model
        else None,
        "numbers": meter.analyse([c for c in calls if c["turn"] in held], turns),
        "others": [
            other
            for other, branches in sorted(others.items())
            if any(names(value, meter, [other, *branches]) for value in spawned)
        ],
    }


def lines_of(label, name, found):
    """The lines of one block, under the segment table."""
    head = f"  {label}  "
    if "unread" in found:
        return [
            f"{head}{name}: the session's transcript is absent or cannot be "
            f"opened, so there is no window to read"
        ]
    if "unnamed" in found:
        return [
            f"{head}{name}: it holds no `Agent` call naming this work item, so "
            f"there is no window to read"
        ]
    tokens = found["tokens"] or {}
    others = (
        f"other work items in the window: {', '.join(found['others'])}"
        if found["others"]
        else "no other work item is named by a spawn in the window"
    )
    return [
        head + text
        for text in (
            f"session {name}",
            f"window {found['first']} to {found['last']}",
            f"model calls {number(found['count'])}",
            f"context {number(found['at_spawn'])} at the first spawn, "
            f"{number(found['mean'])} mean, {number(found['largest'])} largest",
            f"output {number(tokens.get('output'))}, "
            f"cache write {number(tokens.get('cache_write'))}, "
            f"cache read {number(tokens.get('cache_read'))}",
            others,
        )
    ]


def read(meter, segments, keys, others):
    """`(rows, lines)` for the sessions SEGMENTS stand under: a row for the
    segment table per session with a window, and each session's lines.

    KEYS are the work item's directory name and branch, and OTHERS the other
    work items, `{directory name: [branches]}`. Sessions with a window come in
    the order their windows open, and the rest follow in the order of their
    file names; each is numbered in that order."""
    root = meter.projects_dir()
    sessions = sorted({s for s in (session_of(p, root) for p in segments) if s})
    read_in = [(path, figures(path, meter, keys, others)) for path in sessions]

    def order(item):
        path, found = item
        if "first" in found:
            opened = found["opened"]
            return (0, opened is None, opened.timestamp() if opened else 0, path)
        return (1, False, 0, os.path.basename(path), path)

    rows, lines = [], []
    for position, (path, found) in enumerate(sorted(read_in, key=order), 1):
        label = f"orchestrator {position}"
        lines += lines_of(label, os.path.basename(path), found)
        if "first" not in found:
            continue
        tokens = found["tokens"]
        rows.append(
            {
                "agent": label,
                "named": True,
                "slice": 1,
                "slices": 1,
                "numbers": found["numbers"],
                "tokens": tokens,
                "largest_context": found["largest"],
            }
        )
    return rows, lines
