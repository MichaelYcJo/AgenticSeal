"""probe.py <path>... [--since <date>]: what a crafter's tool results held
before its first edit.

#2057 read this once with probes of its framer (its design, G1 to G5), and
this script gives the next reading the same method (its handover H2). Each
path is a crafter's transcript, a `.jsonl` file with the `.meta.json` the
harness writes beside it, or a session's directory that holds `subagents/`,
of which it reads each transcript whose `.meta.json` names a crafter. It
prints Markdown and writes nothing:

- for each crafter, the turns to its first hand-back and in all, the turn of
  its first edit, its context at the first turn, at the first edit and at
  its largest, its cache-read tokens to the first hand-back and in all, and
  the turns after which a compaction fell;
- for each crafter, the bytes its tool results held before its first edit,
  by file for a `Read` and by tool for every other call, each file marked as
  read whole or in part and as the installed plugin's copy, the copy of a
  plugin directory a preload names, the tree's copy or a file outside the
  tree;
- the same bytes summed over every crafter it read.

A turn is one assistant message, its entries joined by the message id, and
its usage is the first entry's. A turn's context is its input, cache-read
and cache-write tokens. The first edit is the first call of `Edit`, `Write`,
`MultiEdit` or `NotebookEdit`, wherever it writes, so a probe file written
to a scratch directory is one; a file a shell command writes is not. A tool
result counts before the first edit where the turn that made its call comes
before the turn of the first edit, and its bytes are the UTF-8 bytes of its
text. The first hand-back is the first call of `SubagentHandback`. A
transcript with no hand-back, or with no edit, is read to its end and says
so, and its figures at that point are those of its last turn. A
compaction is a `system` entry of the subtype `compact_boundary`, and it
falls after the turn before it. A `Read` with neither `offset` nor `limit` reads the file whole. A
path under `plugins/cache/<marketplace>/<plugin>/<version>/` is the
installed plugin's copy of that version. A path under a root the transcript
names is the tree's: a root is each `cwd` its entries give, the directory
above the records root in a path one of its calls names, and each directory
a `git -C` of its shell commands names. A path under a plugin directory that
a preload names outside the cache is that directory's copy, named by its
path from the directory, unless a root holds it at the same depth or deeper.
A preload of a skill under `.claude/skills/`, the project's or the user's,
names no plugin directory. The work item's directory is written `<item>` in
the sums. Each line of a preload that names its base directory
gives the plugin's directory the crafter ran under.

`--since <date>` leaves out a crafter transcript whose first stamp falls
before the date, and counts it. Exit 0 where it printed a reading for each
transcript it was given, 2 where it could not read one, which it names under
`## Not read` with why.
"""

import argparse
import collections
import glob
import json
import os
import re
import statistics
import sys

# exempt from root_name: matches the records root inside a transcript's paths, not this repository's root
ROOT_NAME = "agentory"
THREAD = re.compile(r"(^|/)" + re.escape(ROOT_NAME) + r"/threads/([^/]+)/")
ROOT_IN_PATH = re.compile(r"""(/[^\s'"`;|&<>()]*?)/""" + re.escape(ROOT_NAME) + "/")
GIT_C = re.compile(r"""\bgit\s+-C\s+(?:"([^"]+)"|'([^']+)'|(\S+))""")
CACHE = re.compile(r"(^.*/plugins/cache/[^/]+/[^/]+/([^/]+))/(.+)$")
BASE_DIRECTORY = "Base directory for this skill: "

NAMES_A_PATH = ("file_path", "notebook_path", "path", "command")
EDITS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
HANDBACK = "SubagentHandback"
CRAFTER = "crafter"
TREE = "the tree"
OUTSIDE = "outside the tree"
WHOLE = "whole"
PART = "in part"


class Unreadable(Exception):
    """A path the script prints no reading for, with why."""


def _entries(path):
    """The transcript's entries, and the count of its lines that are not a
    JSON object."""
    entries, bad = [], 0
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            if not line.strip():
                continue
            try:
                entry = json.loads(line)
            except ValueError:
                bad += 1
                continue
            if isinstance(entry, dict) and "type" in entry:
                entries.append(entry)
            else:
                bad += 1
    return entries, bad


def _meta(path):
    """The `.meta.json` beside the transcript at PATH, as a dict."""
    stem = path[: -len(".jsonl")] if path.endswith(".jsonl") else path
    meta = stem + ".meta.json"
    if not os.path.isfile(meta):
        raise Unreadable("no `.meta.json` stands beside it")
    try:
        with open(meta, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as problem:
        raise Unreadable(f"its `.meta.json` cannot be read: {problem}") from None
    if not isinstance(data, dict):
        raise Unreadable("its `.meta.json` holds no object")
    return data


def _is_crafter(meta):
    kind = str(meta.get("agentType") or "")
    return kind == CRAFTER or kind.endswith(":" + CRAFTER)


def _text_of(content):
    """The text of a message's or a tool result's content, its text blocks
    joined by a line end."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )
    return ""


def _context(usage):
    return (
        usage.get("input_tokens", 0)
        + usage.get("cache_read_input_tokens", 0)
        + usage.get("cache_creation_input_tokens", 0)
    )


def _roots(entries):
    """Each directory the transcript names as a tree it worked in."""
    roots = set()
    for entry in entries:
        if entry.get("cwd"):
            roots.add(entry["cwd"].rstrip("/"))
        if entry.get("type") != "assistant":
            continue
        for block in (entry.get("message") or {}).get("content") or []:
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            given = block.get("input") or {}
            words = " ".join(str(given.get(key) or "") for key in NAMES_A_PATH)
            for found in ROOT_IN_PATH.findall(words):
                roots.add(found)
            for found in GIT_C.findall(str(given.get("command") or "")):
                roots.add(next(part for part in found if part).rstrip("/"))
    for root in list(roots):
        if root.endswith("/.git"):
            roots.add(root[: -len("/.git")])
    return sorted(root for root in roots if root)


def _where(path, roots, plugins=()):
    """`(file, where)` for a path a `Read` named. PLUGINS are the plugin
    directories outside the cache that the transcript's preloads name. A path
    under one is that directory's copy, unless a root of the transcript holds
    it at the same depth or deeper, which makes it the tree's. A preload of a
    skill under `.claude/skills/`, the project's or the user's, names no
    plugin directory."""
    cached = CACHE.match(path)
    if cached:
        return cached.group(3), f"installed {cached.group(2)}"
    under = [root for root in roots if path.startswith(root + "/")]
    loaded = [plugin for plugin in plugins if path.startswith(plugin + "/")]
    deepest = max((len(root) for root in under), default=-1)
    if loaded and len(max(loaded, key=len)) > deepest:
        return path[len(max(loaded, key=len)) + 1 :], "the plugin directory"
    if under:
        return path[len(max(under, key=len)) + 1 :], TREE
    return os.path.basename(path), OUTSIDE


def _plugin_directory(base):
    """The plugin's directory a preload's base directory stands in."""
    cached = CACHE.match(base)
    if cached:
        return f"installed {cached.group(2)}"
    return re.sub(r"/skills/[^/]+/?$", "", base)


def _read(path):
    """The reading of one crafter's transcript, as a dict."""
    try:
        entries, bad = _entries(path)
    except OSError as problem:
        raise Unreadable(str(problem)) from None
    if not entries:
        raise Unreadable("it holds no transcript entry")
    meta = _meta(path)
    if not _is_crafter(meta):
        kind = meta.get("agentType") or "no agent type"
        raise Unreadable(f"its `.meta.json` names `{kind}`, not a crafter")
    roots = _roots(entries)
    turn_of, usages, model = {}, [], None
    calls = {}
    first_edit = handback = None
    compactions, plugin, plugins = [], set(), set()
    results = []
    first_stamp = None
    for entry in entries:
        first_stamp = first_stamp or entry.get("timestamp")
        message = entry.get("message") or {}
        if entry.get("type") == "system" and entry.get("subtype") == "compact_boundary":
            compactions.append(len(usages))
        if entry.get("type") == "assistant":
            key = message.get("id") or entry.get("uuid")
            if key not in turn_of:
                turn_of[key] = len(usages) + 1
                usages.append(message.get("usage") or {})
                model = model or message.get("model")
            turn = turn_of[key]
            for block in message.get("content") or []:
                if not isinstance(block, dict) or block.get("type") != "tool_use":
                    continue
                calls[block.get("id")] = (block.get("name"), block.get("input"), turn)
                if block.get("name") in EDITS and first_edit is None:
                    first_edit = turn
                if block.get("name") == HANDBACK and handback is None:
                    handback = turn
        elif entry.get("type") == "user":
            content = message.get("content")
            for line in _text_of(content).split("\n"):
                if line.startswith(BASE_DIRECTORY):
                    base = line[len(BASE_DIRECTORY) :].strip()
                    plugin.add(_plugin_directory(base))
                    # A skill of the project or of the user stands under
                    # `.claude/skills/<name>/` and names no plugin directory.
                    if not CACHE.match(base) and "/.claude/skills/" not in base:
                        plugins.add(_plugin_directory(base).rstrip("/"))
            if isinstance(content, list):
                for block in content:
                    if isinstance(block, dict) and block.get("type") == "tool_result":
                        results.append(block)
    if not usages:
        raise Unreadable("it holds no assistant turn")
    held = collections.defaultdict(lambda: [0, 0])
    for block in results:
        name, given, turn = calls.get(block.get("tool_use_id"), (None, None, None))
        if turn is None or (first_edit is not None and turn >= first_edit):
            continue
        size = len(_text_of(block.get("content")).encode("utf-8"))
        given = given if isinstance(given, dict) else {}
        if name == "Read" and given.get("file_path"):
            whole = "offset" not in given and "limit" not in given
            file, where = _where(given["file_path"], roots, sorted(plugins))
            key = (file, WHOLE if whole else PART, where)
        else:
            key = (f"({name or 'a call the transcript does not hold'})", "", "")
        held[key][0] += size
        held[key][1] += 1
    contexts = [_context(usage) for usage in usages]
    cache = [usage.get("cache_read_input_tokens", 0) for usage in usages]
    end = handback or len(usages)
    edit = first_edit or len(usages)
    return {
        "label": _label(path),
        "description": meta.get("description") or "",
        "model": model or meta.get("model") or "not named",
        "first stamp": first_stamp or "",
        "turns to hand-back": end,
        "turns": len(usages),
        "first edit": first_edit,
        "handback": handback,
        "context first": contexts[0],
        "context at edit": contexts[edit - 1],
        "largest to hand-back": max(contexts[:end]),
        "largest": max(contexts),
        "cache to hand-back": sum(cache[:end]),
        "cache": sum(cache),
        "compactions": compactions,
        "plugin": sorted(plugin),
        "held": dict(held),
        "bad lines": bad,
    }


def _label(path):
    """`<session's first 8>/<file stem>` for a subagent's transcript."""
    stem = os.path.basename(path)
    stem = stem[: -len(".jsonl")] if stem.endswith(".jsonl") else stem
    parent = os.path.dirname(os.path.abspath(path))
    if os.path.basename(parent) == "subagents":
        return f"{os.path.basename(os.path.dirname(parent))[:8]}/{stem}"
    return stem


def _transcripts(paths, not_read):
    """Each transcript the paths give, in order, as `(path, given)`, where
    GIVEN says the path named the transcript itself. A path that gives none
    goes to NOT_READ with why."""
    found = []
    for path in paths:
        if os.path.isfile(path):
            found.append((path, True))
        elif os.path.isdir(os.path.join(path, "subagents")):
            for transcript in sorted(
                glob.glob(os.path.join(path, "subagents", "*.jsonl"))
            ):
                found.append((transcript, False))
        elif os.path.isdir(path):
            not_read.append(
                (
                    path,
                    "it is neither a transcript nor a directory holding `subagents/`",
                )
            )
        else:
            not_read.append((path, "no file or directory stands at it"))
    return found


def _another_agents(path):
    """Whether the transcript at PATH, found in a session's directory, has a
    `.meta.json` that names an agent other than a crafter."""
    try:
        return not _is_crafter(_meta(path))
    except Unreadable:
        return False


def _number(value):
    return f"{value:,}"


def _print_crafters(readings):
    print("## The crafters\n")
    print(
        "| Transcript | Spawned as | First stamp | Turns to the first hand-back "
        "| Turns | First edit at turn | Context at turn 1 "
        "| Context at the first edit | Largest context to the first hand-back "
        "| Largest context | Cache-read to the first hand-back | Cache-read "
        "| Compacted after turn |"
    )
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for reading in readings:
        edit = reading["first edit"]
        compacted = ", ".join(str(turn) for turn in reading["compactions"]) or "none"
        description = reading["description"].replace("|", "\\|")
        print(
            f"| {reading['label']} | {description} | {reading['first stamp'][:16]} "
            f"| {reading['turns to hand-back']} | {reading['turns']} "
            f"| {edit if edit else 'no edit'} | {_number(reading['context first'])} "
            f"| {_number(reading['context at edit'])} "
            f"| {_number(reading['largest to hand-back'])} "
            f"| {_number(reading['largest'])} "
            f"| {_number(reading['cache to hand-back'])} "
            f"| {_number(reading['cache'])} | {compacted} |"
        )
    if len(readings) > 1:

        def median(key):
            value = statistics.median(reading[key] for reading in readings)
            return f"{value:,.1f}".removesuffix(".0")

        print(
            f"\nMedians over {len(readings)} crafters: context at the first edit "
            f"{median('context at edit')}, turns to the first hand-back "
            f"{median('turns to hand-back')}, turns {median('turns')}, cache-read "
            f"to the first hand-back {median('cache to hand-back')}, cache-read "
            f"{median('cache')}."
        )


def _print_held(held, title):
    print(f"\n{title}\n")
    whole = sum(size for size, _count in held.values())
    print("| Bytes | Share | Results | File or tool | Read | Where |")
    print("|---|---|---|---|---|---|")
    for (file, read, where), (size, count) in sorted(
        held.items(), key=lambda item: (-item[1][0], item[0])
    ):
        share = f"{100 * size / whole:.1f}%" if whole else "-"
        name = file if file.startswith("(") else f"`{file}`"
        print(
            f"| {_number(size)} | {share} | {count} | {name} "
            f"| {read or '-'} | {where or '-'} |"
        )
    print(f"| {_number(whole)} | | {sum(c for _s, c in held.values())} | all | | |")


def _print_one(reading):
    print(f"\n## {reading['label']}: {reading['description']}\n")
    notes = [f"Model `{reading['model']}`."]
    if reading["plugin"]:
        notes.append("Skills loaded from: " + "; ".join(reading["plugin"]) + ".")
    else:
        notes.append("No line of the transcript names a skill's base directory.")
    if reading["first edit"] is None:
        notes.append("It holds no edit, so it is read to its end.")
    if reading["handback"] is None:
        notes.append("It holds no hand-back call, so it is read to its end.")
    if reading["compactions"]:
        turns = ", ".join(str(turn) for turn in reading["compactions"])
        notes.append(f"A compaction fell after turn {turns}.")
    if reading["bad lines"]:
        notes.append(
            f"Lines of it that are no transcript entry, and were not read: "
            f"{reading['bad lines']}."
        )
    print(" ".join(notes))
    _print_held(reading["held"], "Tool results before the first edit:")


def _summed(readings):
    held = collections.defaultdict(lambda: [0, 0])
    for reading in readings:
        for (file, read, where), (size, count) in reading["held"].items():
            key = (
                THREAD.sub(r"\1" + ROOT_NAME + "/threads/<item>/", file),
                read,
                where,
            )
            held[key][0] += size
            held[key][1] += count
    return dict(held)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="probe.py",
        description="What a crafter's tool results held before its first edit.",
    )
    parser.add_argument(
        "paths",
        nargs="+",
        help="a crafter's transcript, or a session's directory holding subagents/",
    )
    parser.add_argument(
        "--since",
        help="leave out a crafter transcript whose first stamp falls before "
        "this date, YYYY-MM-DD",
    )
    args = parser.parse_args(argv)
    not_read, readings, others, early = [], [], 0, 0
    for path, given in _transcripts(args.paths, not_read):
        if not given and _another_agents(path):
            others += 1
            continue
        try:
            reading = _read(path)
        except Unreadable as problem:
            not_read.append((path, str(problem)))
            continue
        if args.since and reading["first stamp"][:10] < args.since:
            early += 1
            continue
        readings.append(reading)
    print("# What a crafter's tool results held before its first edit\n")
    if readings:
        _print_crafters(readings)
    else:
        print("No crafter transcript was read.")
    if others:
        print(f"\nTranscripts of other agents passed over: {others}.")
    if early:
        print(
            "\nCrafter transcripts left out because their first stamp falls "
            f"before {args.since}: {early}."
        )
    for reading in readings:
        _print_one(reading)
    if len(readings) > 1:
        print("\n## Every crafter read, before its first edit")
        _print_held(_summed(readings), "Tool results summed over the crafters:")
    if not_read:
        print("\n## Not read\n")
        for path, why in not_read:
            print(f"- `{path}`: {why}")
        return 2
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
    sys.exit(main())
