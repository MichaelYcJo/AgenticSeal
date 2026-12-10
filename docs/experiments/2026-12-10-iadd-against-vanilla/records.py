"""records.py <transcript.jsonl> [--clone <dir> --base <commit>]: what a run's
work-item records cost to write and to read.

#1938 measured this once with a probe (its design, *The reading of Asked 1*,
G3 to G6), and this script gives the next measurement the same method. It
prints Markdown tables and writes nothing:

- for each segment (the session, and each subagent whose transcript stands
  under `<transcript>/subagents/`) and for the run, output tokens and model
  minutes by what the turn wrote, and among them the work item's records by
  file;
- for each segment, the characters of its tool results, the work item's
  records and the plugin's text among them;
- with `--clone`, each commit of `<base>..HEAD` with whether it touches the
  work item's records alone, and each record of the work items that range
  touched, at HEAD, in bytes by `## ` section and by kind of paragraph.

A turn is one assistant message, its entries joined by the message id. Its
thinking tokens are charged to `thinking`, by the count its usage gives; the
rest of its output tokens are charged to what each of its blocks wrote, a
tool call by the characters of its input and a text block by its own, in
proportion, and a turn that wrote no such block charges them to `thinking`.
A model minute runs from the entry before the turn to the turn's last entry,
and is split the same way. A tool result counts as the records' where its
call read a record by path, where its shell command names a record by its
path or its file name, or, in a diff, by the path of each file's part; a
`git commit`'s output is no read. A kind is read from the words of a path or
a command, so a command that names a record and prints more is charged to
the records whole.

Exit 0 where it printed, 2 where the transcript cannot be read. Where it
cannot read a subagent's transcript or the clone, it prints the tables it
can and names each one it left out under `## Left out`.
"""

import argparse
import collections
import datetime
import glob
import json
import os
import re
import subprocess
import sys

# exempt from root_name: matches the records root inside a transcript's paths and a run's clone, not this repository's root
ROOT_NAME = "agentory"
THREADS = re.escape(ROOT_NAME) + r"/threads/"
RECORD_PATH = re.compile(THREADS + r"""([^/\s'"`]+)/([^\s'"`:;|)]+)""")
RECORD_NAME = re.compile(
    r"(?<![\w.-])("
    r"frame/(?:design|plan|questions)\.md|frame/keep-[\w-]+\.txt"
    r"|trail/rounds/round-\d+\.md|trail/phases/phase-\d+\.md|trail/gate\.md"
    r"|routing\.md|gaps\.md|changelog\.md|inspection\.md|pr(?:\.[a-z]{2})?\.md"
    r")(?![\w.-])"
)
PLUGIN_TEXT = re.compile(
    r"""(?:^|[\s/'"])(?:skills|agents|templates)/|plugins/cache/|SKILL\.md"""
)
GIT_COMMIT = re.compile(r"\bgit\b(?:\s+-C\s+\S+)?\s+commit\b")

THINKING = "thinking"
RECORD = "a record of a work item, by Write or Edit"
CODE = "code, tests and scratch files, by Write or Edit"
COMMIT = "git commit"
SHELL = "other shell commands"
REPORT = "a hand-back, a report or a note"
SPAWN = "spawn prompts and messages to agents"
OTHER = "other tool calls"
KINDS = (THINKING, RECORD, CODE, COMMIT, SHELL, REPORT, SPAWN, OTHER)

EDITS = ("Write", "Edit", "MultiEdit", "NotebookEdit")
SPAWNS = ("Agent", "Task", "SendMessage")
SESSION = "the session"
RUN = "the run"


class Unreadable(Exception):
    """A transcript that holds no turn the script can read."""


def _time(stamp):
    return datetime.datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def _record(path):
    """`(item, file)` for a path inside a work item's directory, or None."""
    found = RECORD_PATH.search(path or "")
    return (found.group(1), found.group(2)) if found else None


def _load(path):
    """The turns of one transcript, in order, and its tool results by id.

    A turn is `{before, last, out, think, blocks}`: the time of the entry
    before its first entry, the time of its last entry, its output and
    thinking tokens, and its tool-use and text blocks."""
    turns, order, results, before = {}, [], {}, None
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if not isinstance(entry, dict):
                continue
            stamp = entry.get("timestamp")
            message = entry.get("message") or {}
            if message.get("role") == "assistant" and message.get("id"):
                key = message["id"]
                if key not in turns:
                    turns[key] = dict(
                        before=before, last=stamp, out=0, think=0, blocks=[]
                    )
                    order.append(key)
                turn = turns[key]
                turn["last"] = stamp or turn["last"]
                usage = message.get("usage") or {}
                turn["out"] = usage.get("output_tokens") or turn["out"]
                details = usage.get("output_tokens_details") or {}
                turn["think"] = details.get("thinking_tokens") or turn["think"]
                for block in message.get("content") or []:
                    if not isinstance(block, dict):
                        continue
                    if block.get("type") == "tool_use":
                        turn["blocks"].append(
                            (
                                "tool",
                                block.get("id"),
                                block.get("name"),
                                block.get("input") or {},
                            )
                        )
                    elif block.get("type") == "text":
                        turn["blocks"].append(
                            ("text", None, None, block.get("text") or "")
                        )
            elif message.get("role") == "user" and isinstance(
                message.get("content"), list
            ):
                for block in message["content"]:
                    if isinstance(block, dict) and block.get("type") == "tool_result":
                        content = block.get("content")
                        if isinstance(content, list):
                            content = "".join(
                                part.get("text") or ""
                                for part in content
                                if isinstance(part, dict)
                            )
                        results[block.get("tool_use_id")] = (
                            content if isinstance(content, str) else ""
                        )
            if stamp:
                before = stamp
    if not order:
        raise Unreadable("it holds no assistant message")
    return [turns[key] for key in order], results


def _kind(name, payload):
    """What a tool call wrote, and the record it wrote where it wrote one."""
    if name in EDITS:
        found = _record(payload.get("file_path") or payload.get("notebook_path") or "")
        return (RECORD, found[1]) if found else (CODE, None)
    if name == "Bash":
        return (
            COMMIT if GIT_COMMIT.search(payload.get("command") or "") else SHELL
        ), None
    if name in SPAWNS:
        return SPAWN, None
    if name == "SubagentHandback":
        return REPORT, None
    return OTHER, None


def _charge(turns):
    """`(tokens, seconds)`, two Counters keyed by kind, and the same two
    keyed by record file, over TURNS."""
    tokens, seconds = collections.Counter(), collections.Counter()
    by_file, file_seconds = collections.Counter(), collections.Counter()
    for turn in turns:
        span = 0.0
        if turn["before"] and turn["last"]:
            span = max(
                (_time(turn["last"]) - _time(turn["before"])).total_seconds(), 0.0
            )
        out, think = turn["out"], min(turn["think"], turn["out"])
        share = think / out if out else 0.0
        tokens[THINKING] += think
        seconds[THINKING] += span * share
        parts = []
        for kind, _key, name, payload in turn["blocks"]:
            if kind == "tool":
                written, record = _kind(name, payload)
                size = len(json.dumps(payload, ensure_ascii=False))
            else:
                written, record, size = REPORT, None, len(payload)
            parts.append((written, record, size))
        rest = out - think
        if not parts:
            tokens[THINKING] += rest
            seconds[THINKING] += span * (1 - share)
            continue
        whole = sum(size for _w, _r, size in parts) or 1
        for written, record, size in parts:
            part_tokens = rest * size / whole
            part_seconds = span * (1 - share) * size / whole
            tokens[written] += part_tokens
            seconds[written] += part_seconds
            if record:
                by_file[record] += part_tokens
                file_seconds[record] += part_seconds
    return tokens, seconds, by_file, file_seconds


def _names_a_record(command):
    return bool(RECORD_PATH.search(command) or RECORD_NAME.search(command))


def _read(name, payload, text):
    """`(records, plugin)`, the characters of TEXT that are the work item's
    records and the plugin's text."""
    if "diff --git " in text:
        records = 0
        for part in re.split(r"(?m)^(?=diff --git )", text):
            if part.startswith("diff --git ") and _record(part.split("\n", 1)[0]):
                records += len(part)
        return records, 0
    if name == "Read":
        path = payload.get("file_path") or ""
        if _record(path):
            return len(text), 0
        return 0, len(text) if PLUGIN_TEXT.search(path) else 0
    if name == "Bash":
        command = payload.get("command") or ""
        if GIT_COMMIT.search(command):
            return 0, 0
        if _names_a_record(command):
            return len(text), 0
        return 0, len(text) if PLUGIN_TEXT.search(command) else 0
    return 0, 0


def _reads(turns, results):
    """`(all, records, plugin)` characters of the tool results of TURNS."""
    total = records = plugin = 0
    for turn in turns:
        for kind, key, name, payload in turn["blocks"]:
            if kind != "tool" or key not in results:
                continue
            text = results[key]
            total += len(text)
            got_records, got_plugin = _read(name, payload, text)
            records += got_records
            plugin += got_plugin
    return total, records, plugin


def _segments(transcript, left_out):
    """`[(name, turns, results)]`: the session, then each subagent by the
    time of its first turn."""
    turns, results = _load(transcript)
    found = []
    directory = os.path.join(transcript[: -len(".jsonl")], "subagents")
    paths = sorted(glob.glob(os.path.join(directory, "*.jsonl")))
    if not paths:
        left_out.append(
            f"the subagents' segments: no subagent transcript stands under `{directory}`, "
            "so each table holds the session alone"
        )
    for path in paths:
        try:
            sub_turns, sub_results = _load(path)
        except (OSError, Unreadable) as problem:
            left_out.append(f"the segment of `{path}`: {problem}")
            continue
        try:
            with open(
                path[: -len(".jsonl")] + ".meta.json", encoding="utf-8"
            ) as handle:
                meta = json.load(handle)
        except (OSError, ValueError):
            meta = {}
        kind = str(meta.get("agentType") or "an agent").split(":")[-1]
        name = f"{kind}: {meta.get('description') or os.path.basename(path)}"
        first = next((t["last"] for t in sub_turns if t["last"]), "")
        found.append((first, name, sub_turns, sub_results))
    found.sort(key=lambda segment: segment[0])
    return [(SESSION, turns, results)] + [(n, t, r) for _f, n, t, r in found]


def _tokens(value):
    return f"{round(value):,}"


def _minutes(value):
    return f"{value / 60:.1f}"


def _share(part, whole):
    return f"{100 * part / whole:.1f}%" if whole else "0.0%"


def _print_writing(segments):
    print("## Output tokens and model minutes by what the turn wrote\n")
    print(
        "| Segment | What the turn wrote | Output tokens | Share of the segment | Model minutes |"
    )
    print("|---|---|---|---|---|")
    run = [collections.Counter() for _ in range(4)]
    charged = []
    for name, turns, _results in segments:
        counts = _charge(turns)
        charged.append((name, counts))
        for total, part in zip(run, counts, strict=False):
            total.update(part)
    for name, (tokens, seconds, _f, _s) in [*charged, (RUN, tuple(run))]:
        whole = sum(tokens.values())
        for kind in KINDS:
            if tokens[kind] or seconds[kind]:
                print(
                    f"| {name} | {kind} | {_tokens(tokens[kind])} | "
                    f"{_share(tokens[kind], whole)} | {_minutes(seconds[kind])} |"
                )
    print("\n## The work item's records written, by file\n")
    if not run[2]:
        print("No turn wrote a record of a work item by Write or Edit.")
        return
    print("| Segment | Record | Output tokens | Model minutes |")
    print("|---|---|---|---|")
    for name, (_t, _s, by_file, file_seconds) in [*charged, (RUN, tuple(run))]:
        for record in sorted(by_file):
            print(
                f"| {name} | {record} | {_tokens(by_file[record])} | {_minutes(file_seconds[record])} |"
            )


def _print_reading(segments):
    print("\n## What each segment read\n")
    print(
        "| Segment | Tool results, characters | The work item's records among them "
        "| Share | Plugin text among them |"
    )
    print("|---|---|---|---|---|")
    run = [0, 0, 0]
    for name, turns, results in segments:
        counts = _reads(turns, results)
        run = [a + b for a, b in zip(run, counts, strict=False)]
        _reading_row(name, counts)
    _reading_row(RUN, run)


def _reading_row(name, counts):
    total, records, plugin = counts
    print(
        f"| {name} | {total:,} | {records:,} | {_share(records, total)} | {plugin:,} |"
    )


def _git(clone, *args):
    """git's stdout in CLONE, or raise OSError naming what git said."""
    done = subprocess.run(
        ["git", "-C", clone, *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    if done.returncode:
        said = (done.stderr.strip().split("\n") or [""])[0]
        raise OSError(
            f"`git -C {clone} {' '.join(args)}` exited {done.returncode}: {said}"
        )
    return done.stdout


def _commits(clone, base):
    """`[(hash, when, subject, [paths])]` of `<base>..HEAD`, oldest first."""
    log = _git(
        clone,
        "log",
        "--reverse",
        "--format=%x1e%h%x1f%cI%x1f%s",
        "--name-only",
        f"{base}..HEAD",
    )
    found = []
    for block in log.split("\x1e")[1:]:
        head, _, names = block.partition("\n")
        short, when, subject = head.split("\x1f", 2)
        found.append(
            (short, when, subject, [n for n in names.split("\n") if n.strip()])
        )
    return found


def _print_commits(commits, base):
    print(f"\n## The commits of `{base}..HEAD`\n")
    print(
        "| Commit | Committed | Subject | The work item's records alone | Records it touched |"
    )
    print("|---|---|---|---|---|")
    alone = 0
    for short, when, subject, paths in commits:
        records = [_record(path) for path in paths]
        only = bool(paths) and all(records)
        alone += only
        touched = ", ".join(sorted({found[1] for found in records if found})) or "none"
        cell = subject.replace("|", "\\|")
        print(f"| {short} | {when} | {cell} | {'yes' if only else 'no'} | {touched} |")
    print(
        f"\n{len(commits)} commits, {alone} of them touching the work item's records alone."
    )


LINE_KINDS = (
    ("What matched", re.compile(r"^(?:[-*]\s+)?What matched:")),
    ("Why it matters", re.compile(r"^(?:[-*]\s+)?Why it matters:")),
)


def _sections(text):
    """`[(section, Counter)]` in order: each `## ` section's bytes, whole and
    by kind: `iadd` blocks, `What matched:` lines, `Why it matters:`
    paragraphs and `rejected` table rows."""
    found = [("(above the first section)", collections.Counter())]
    fence, kind = None, None
    for line in text.split("\n"):
        size = len(line.encode("utf-8")) + 1
        counts = found[-1][1]
        if fence is not None:
            if fence == "iadd":
                counts["iadd"] += size
            counts["bytes"] += size
            if line.strip().startswith("```"):
                fence = None
            continue
        if line.startswith("```"):
            fence = line.strip()[3:].strip()
            if fence == "iadd":
                counts["iadd"] += size
            counts["bytes"] += size
            kind = None
            continue
        if line.startswith("## "):
            found.append((line[3:].strip(), collections.Counter(bytes=size)))
            kind = None
            continue
        counts["bytes"] += size
        stripped = line.strip()
        if not stripped:
            kind = None
            continue
        if stripped.startswith("|"):
            kind = None
            cells = [
                cell.strip().strip("`*") for cell in stripped.strip("|").split("|")
            ]
            if cells and cells[-1].startswith("rejected"):
                counts["rejected"] += size
            continue
        named = next(
            (name for name, pattern in LINE_KINDS if pattern.match(stripped)), None
        )
        kind = named or kind
        if kind:
            counts[kind] += size
    if text.endswith("\n"):
        found[-1][1]["bytes"] -= 1
    return [(name, counts) for name, counts in found if counts["bytes"] > 0]


def _print_records(clone, commits):
    items = sorted(
        {
            found[0]
            for _s, _w, _j, paths in commits
            for found in map(_record, paths)
            if found
        }
    )
    print("\n## The records at HEAD, by section\n")
    if not items:
        print("No commit of the range touches a work item's directory.")
        return
    print(
        "| Record | Section | Bytes | `iadd` blocks | `What matched:` lines "
        "| `Why it matters:` | `rejected` rows |"
    )
    print("|---|---|---|---|---|---|---|")
    for item in items:
        prefix = ROOT_NAME + "/threads/" + item + "/"
        listed = _git(clone, "ls-tree", "-r", "--name-only", "HEAD", "--", prefix)
        paths = [p for p in listed.split("\n") if p.endswith((".md", ".txt"))]
        if not paths:
            print(f"| {item} | holds no record at HEAD | 0 | 0 | 0 | 0 | 0 |")
        for path in paths:
            text = _git(clone, "show", f"HEAD:{path}")
            name = path[len(ROOT_NAME + "/threads/") :]
            parts = _sections(text)
            whole = collections.Counter()
            for _section, counts in parts:
                whole.update(counts)
            whole["bytes"] = len(text.encode("utf-8"))
            for section, counts in [("(the whole file)", whole), *parts]:
                cell = section.replace("|", "\\|")
                print(
                    f"| {name} | {cell} | {counts['bytes']:,} | {counts['iadd']:,} | "
                    f"{counts['What matched']:,} | {counts['Why it matters']:,} | "
                    f"{counts['rejected']:,} |"
                )


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="records.py",
        description="What a run's work-item records cost to write and to read.",
    )
    parser.add_argument("transcript", help="the session's transcript, a .jsonl file")
    parser.add_argument("--clone", help="the run's clone, read with git")
    parser.add_argument("--base", help="the commit the run's branch started from")
    args = parser.parse_args(argv)
    if bool(args.clone) != bool(args.base):
        parser.error("--clone and --base are given together")
    left_out = []
    try:
        segments = _segments(args.transcript, left_out)
    except (OSError, Unreadable) as problem:
        print(f"records.py: cannot read {args.transcript}: {problem}", file=sys.stderr)
        return 2
    print(f"# What the records cost: {os.path.basename(args.transcript)}\n")
    _print_writing(segments)
    _print_reading(segments)
    if args.clone:
        try:
            commits = _commits(args.clone, args.base)
        except OSError as problem:
            left_out.append(
                f"the commits of `{args.base}..HEAD` and the records at HEAD: {problem}"
            )
        else:
            _print_commits(commits, args.base)
            try:
                _print_records(args.clone, commits)
            except OSError as problem:
                left_out.append(f"the rest of the records at HEAD: {problem}")
    if left_out:
        print("\n## Left out\n")
        for line in left_out:
            print(f"- {line}")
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
