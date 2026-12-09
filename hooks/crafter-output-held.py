#!/usr/bin/env python3
"""PostToolUse on `Bash`: hold the long output of a crafter's call that
succeeds in a file under the clone's common git directory, and hand the
crafter its first and last lines under a line naming the file.

A result stays in the crafter's context and is read again with every later
call of its spawn, so a long output it needed a few lines of costs it on
each of them. #1917 measured the hold's bound over the Owlery crafters'
transcripts (its `frame/design.md` G5): a `Bash` result over `THRESHOLD`
bytes that keeps `KEPT` bytes saves at most 15.6% of their weight, and the
saving survives a read of every held file again.

The hook reads the payload's `agent_type`, which must read `CRAFTER`
exactly, as a plugin's hook inside a subagent receives it; its `tool_name`,
`Bash`; its `tool_input`'s `command`; its `tool_response`'s `stdout`,
`stderr` and `isImage`; its `agent_id` and `tool_use_id`; and its `cwd`. The
output of a call that succeeds is held where `stdout` and `stderr` together,
as UTF-8, pass `THRESHOLD` bytes. The whole output, `stdout` then
`stderr`, is written to
`<git-common-dir>/HELD_DIR/<agent_id>/<tool_use_id>.txt`, the common git
directory read from the `cwd`, so every linked worktree of the clone shares
it and git never commits it. The result's `stdout` is then replaced by a
first line `Output held: <N> bytes at <path>`, `<N>` the whole output's byte
count, and after it the output's first and last lines, `KEPT` bytes at most
together, with one line between them counting the lines and the bytes left
out. The result's `stderr` is emptied and its other fields keep their
values. Where the hook holds an output, it also removes each held file
whose last change is older than `AGE`, and each crafter's directory left
empty whose own last change is older than that.

Claude Code runs this event after a call that succeeds. A call that fails,
as a command that exits non-zero does, runs `PostToolUseFailure`, which the
plugin does not hook, so its output reaches the crafter whole.

A command whose text names `HELD_DIR` reads a held file, so its output
reaches the crafter whole: a read of a held file never yields a second one.

**It fails toward the output reaching the crafter whole.** A payload that is
not a JSON object, another agent's or the main session's, a field that is
missing or of another shape, an image, an `agent_id` or a `tool_use_id`
that cannot name a file (`NAMEABLE`), a relative `cwd`, a `cwd` in no
repository, a git that does not start, a directory that cannot be made, a
link at `HELD_DIR`, at the crafter's directory or at the call's file, and a
file of the call that stands already each print nothing, and so does anything that raises: the
`__main__` block turns every raise into exit 0. A removal that fails leaves
that file and goes on. A wrong hold costs the crafter one read of the file;
a wrong pass-through costs only context. It refuses nothing and never stops
a turn. Its command in `hooks/hooks.json` ends with ` || exit 0`, so the
command exits 0 whatever happens, a file its interpreter cannot load among
them.

It starts one `git rev-parse --show-toplevel` where an output passes
`THRESHOLD`, plus the one `lib/optin.py#git_common_dir` asks from a linked
worktree, and none otherwise. It reaches no network. A `PowerShell` result and a `Read`
result are not held, since `hooks/hooks.json` matches it to `Bash` alone.
"""

import json
import os
import re
import sys
import time

LIB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib")

# The one agent whose results are held, as a plugin's hook inside the
# subagent reads its `agent_type`: the plugin's name, then the agent's.
CRAFTER = "agentic:crafter"

# The bytes an output passes before it is held, and the bytes of its first
# and last lines the crafter keeps, half of them at most for its first lines.
THRESHOLD = 6_000
KEPT = 2_000
HEAD = KEPT // 2

# The directory of held outputs under the common git directory, and the age
# past which a held file is removed.
HELD_DIR = "agentic-held"
AGE = 7 * 24 * 60 * 60

# An `agent_id` or a `tool_use_id` that can name a file on every platform:
# it opens with a letter or a digit, holds only those and `.`, `_` and `-`,
# and is at most 128 characters. Anything else, a path separator among it,
# names no file.
NAMEABLE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}")


def _kept(lines, room):
    """The bytes of the whole LINES, taken in order, that fit in ROOM bytes,
    or ROOM where the first line alone does not fit."""
    used = 0
    for line in lines:
        if used + len(line) > room:
            break
        used += len(line)
    return used or room


def _boundary(data, at, step):
    """AT in DATA, moved by STEP until it stands where a UTF-8 character
    begins, so a line cut within itself is cut between characters."""
    while 0 < at < len(data) and data[at] & 0xC0 == 0x80:
        at += step
    return at


def _shown(data, path):
    """H1's text for the held output DATA at PATH: the first line naming
    them, the first lines, the line counting what was left out, and the
    last lines."""
    lines = data.splitlines(True)
    head = _boundary(data, _kept(lines, HEAD), -1)
    tail = _boundary(data, len(data) - _kept(reversed(lines), KEPT - head), 1)
    left = data[head:tail]
    first = data[:head].decode("utf-8")
    if not first.endswith("\n"):
        first += "\n"
    return (
        "Output held: "
        + str(len(data))
        + " bytes at "
        + path
        + "\n"
        + first
        + "["
        + str(left.count(b"\n"))
        + " lines, "
        + str(len(left))
        + " bytes, left out here; the file holds the whole output]\n"
        + data[tail:].decode("utf-8")
    )


def _directory(path):
    """Make the directory PATH where it is not there. Raise `OSError` where
    PATH is a link, which `os.mkdir` leaves standing. A file at PATH raises
    at the first open under it."""
    try:
        os.mkdir(path)
    except FileExistsError:
        pass
    if os.path.islink(path):
        raise OSError("a link: " + path)


def _write(common, agent, tool, data):
    """Write DATA to the held file of the call TOOL of AGENT under the
    common git directory COMMON, and return its path. Raise `OSError` where
    a directory cannot be made, a link stands on the path, or the file
    stands already."""
    held = os.path.join(common, HELD_DIR)
    own = os.path.join(held, agent)
    _directory(held)
    _directory(own)
    path = os.path.join(own, tool + ".txt")
    # `O_EXCL` with `O_CREAT` refuses a file or a link already at the path,
    # so no call writes another's file or through a link. `O_BINARY`, which
    # only Windows has, keeps its runtime from writing a newline as two
    # bytes, so the file holds the bytes counted.
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(path, flags, 0o600), "wb") as f:
        f.write(data)
    return path


def _prune(held, now):
    """Remove each file under the crafters' directories in HELD whose last
    change is older than `AGE` at NOW, and each such directory left empty
    whose own last change, read before its files were removed, is older
    too. A link is removed as a link and never followed; a removal that
    fails leaves that entry."""
    cutoff = now - AGE
    try:
        with os.scandir(held) as found:
            agents = [e for e in found if e.is_dir(follow_symlinks=False)]
    except OSError:
        return
    for agent in agents:
        try:
            stale = agent.stat(follow_symlinks=False).st_mtime < cutoff
            with os.scandir(agent.path) as found:
                files = [e for e in found if not e.is_dir(follow_symlinks=False)]
        except OSError:
            continue
        for entry in files:
            try:
                if entry.stat(follow_symlinks=False).st_mtime < cutoff:
                    os.remove(entry.path)
            except OSError:
                pass
        if stale:
            try:
                os.rmdir(agent.path)
            except OSError:
                pass


def main():
    """Print the `PostToolUse` object that hands the crafter H1 where the
    payload on stdin holds a crafter's long output, and nothing otherwise.
    A payload that is not a JSON object, or a field of another shape,
    raises here or returns, and the `__main__` block turns every raise into
    exit 0."""
    payload = json.load(sys.stdin)
    if payload.get("agent_type") != CRAFTER or payload.get("tool_name") != "Bash":
        return
    # A `command` that is a list would answer `in` without raising.
    command = payload["tool_input"]["command"]
    if not isinstance(command, str) or HELD_DIR in command:
        return
    response = payload["tool_response"]
    out, err = response["stdout"], response["stderr"]
    if response.get("isImage"):
        return
    # A `stdout` or a `stderr` that is not a string raises here.
    data = (out + err).encode("utf-8", "replace")
    if len(data) <= THRESHOLD:
        return
    agent, tool, cwd = payload["agent_id"], payload["tool_use_id"], payload["cwd"]
    # An `agent_id`, a `tool_use_id` or a `cwd` that is not a string raises
    # at its test below.
    for name in (agent, tool):
        if not NAMEABLE.fullmatch(name):
            return
    # A relative `cwd` would be read against wherever the harness started
    # this process, not where the crafter works.
    if not os.path.isabs(cwd):
        return
    sys.path.insert(0, LIB)
    import optin

    common = optin.git_common_dir(optin.repo_root(cwd))
    if not common:
        return
    path = _write(common, agent, tool, data)
    _prune(os.path.join(common, HELD_DIR), time.time())
    output = dict(response)
    output["stdout"] = _shown(data, path)
    output["stderr"] = ""
    said = {
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "updatedToolOutput": output,
        }
    }
    sys.stdout.write(json.dumps(said) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    # A console that cannot encode what this prints kills it with stdout
    # empty, which is how a hook says "nothing to see here". `lib/console.py`
    # owns the reasoning and the three decisions behind these lines. They are
    # its loop rather than its `to_utf8()`, because they run before `lib/` is
    # imported, which this script survives the absence of.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)
    try:
        main()
    except BaseException:
        pass
    sys.exit(0)
