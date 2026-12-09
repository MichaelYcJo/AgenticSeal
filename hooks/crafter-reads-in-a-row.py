#!/usr/bin/env python3
"""PostToolBatch: tell a crafter, once in each run, that its reads go out
one call at a time.

A crafter that reads one file per call pays a whole call, its context read
again, for each file. Contract rule 10 has asked every agent to issue
independent reads together since 2026-09-03, and in the 15 heaviest Owlery
crafter spawns 5,436 of the 5,916 calls that issued a tool issued one
(#1917's `frame/design.md` G7). A rule read at a spawn's start did not reach
the moment of the habit, so this hook names it there.

The hook reads the payload's `agent_type`, which must read `CRAFTER`
exactly, as a plugin's hook inside a subagent receives it; its `tool_calls`,
each call's `tool_name` and `tool_input`; its `agent_id`; and its `cwd`. A
batch of exactly one call that only reads, by `_reads`, adds one to the
crafter's run; any other batch ends the run. Where a batch makes the run
`RUN` long, the hook prints `LINE` as the batch's `additionalContext`, H3 of
the frame. The run goes on counting past `RUN`, so the line comes once in a
run, and again only in a later one.

The run's length is kept between batches in `<git-common-dir>/READS_DIR/
<agent_id>`, a file holding one number, the common git directory read from
the `cwd`, so every linked worktree of the clone shares it and git never
commits it. A batch that ends the run removes the file, so a crafter whose
last batch is its hand-back leaves none. Where the hook writes a count, it
also removes each count whose last change is older than `AGE`, the files of
crafters stopped within a run.

Whether a `Bash` command only reads is a guess from its words, and the
guess decides only whether the line reaches the crafter's context: a wrong
guess costs the line's tokens or leaves it out.

**It fails toward printing nothing.** A payload that is not a JSON object,
another agent's or the main session's, a field that is missing or of
another shape, an `agent_id` that cannot name a file (`NAMEABLE`), a
relative `cwd`, a `cwd` in no repository, a git that does not start, a
directory that cannot be made and a link at `READS_DIR` each print nothing,
and so does anything that raises: the `__main__` block turns every raise
into exit 0. Through a link at `READS_DIR` the hook writes and removes
nothing, a batch that ends the run among them. A link at the crafter's own
file is read as no count and removed as a link, never followed. It never prints `decision`, `continue`
or `stopReason`, so it refuses nothing and never stops the crafter's loop.
Its command in `hooks/hooks.json` ends with ` || exit 0`, so the command
exits 0 whatever happens, a file its interpreter cannot load among them.

For a crafter's batch it starts one `git rev-parse --show-toplevel`, plus
the one `lib/optin.py#git_common_dir` asks from a linked worktree, and for
any other batch none. It reaches no network.
"""

import json
import os
import re
import shlex
import sys
import time

LIB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib")

# The one agent whose batches are counted, as a plugin's hook inside the
# subagent reads its `agent_type`: the plugin's name, then the agent's.
CRAFTER = "agentic:crafter"

# The batches of one read in a row that bring the line, and the line, H3 of
# #1917's frame, which opens with the words the A/B reading counts.
RUN = 3
LINE = (
    "Reads in a row: your last three calls each read one thing, each in a"
    " call of its own. Reads that do not wait on each other's results go out"
    " in one message, as `skills/agent-contract/SKILL.md` rule 10 states."
)

# The directory of counts under the common git directory, and the age past
# which a count is removed.
READS_DIR = "agentic-reads"
AGE = 7 * 24 * 60 * 60

# An `agent_id` that can name a file on every platform, the form
# `hooks/crafter-output-held.py#NAMEABLE` gives one.
NAMEABLE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}")

# The tools whose every call only reads.
READ_TOOLS = ("Read", "Grep", "Glob")

# The programs whose run, with no argument below, only reads or prints, and
# `cd`, which a read is often written after.
READERS = frozenset(
    {
        "cat", "head", "tail", "sed", "grep", "egrep", "fgrep", "rg", "ls",
        "find", "wc", "nl", "sort", "uniq", "cut", "tr", "diff", "cmp", "file",
        "stat", "du", "tree", "awk", "jq", "echo", "printf", "pwd", "basename",
        "dirname", "realpath", "readlink", "true", "test", "cd", "git",
    }
)  # fmt: skip
# git's subcommands that only read.
GIT_READERS = frozenset(
    {
        "log", "show", "diff", "status", "grep", "ls-files", "ls-tree",
        "rev-parse", "blame", "cat-file", "merge-base", "for-each-ref",
        "describe", "shortlog", "rev-list",
    }
)  # fmt: skip
# git's options before its subcommand that take a value of their own.
GIT_VALUED = ("-C", "-c")
# The arguments that make a reader write or run: `sed`'s in-place edit,
# `find`'s removal and runs, and `sort`'s output file.
WRITING = {
    "sed": ("-i", "--in-place"),
    "find": ("-delete", "-exec", "-execdir", "-ok", "-okdir", "-fprint", "-fls"),
    "sort": ("-o", "--output"),
}
# The words that join two commands of one line.
JOINS = frozenset(("|", "||", "&&", "&", ";", ";;", "(", ")", "|&"))
# Where a redirection may send output without writing a file.
NOWHERE = "/dev/null"


def _writes(word, then):
    """True where the shell word WORD, followed by the word THEN, is a
    redirection that writes a file: a `>` other than one into `NOWHERE` or
    onto another descriptor."""
    if ">" not in word or word.strip("<>&|"):
        return False
    if word.endswith("&") and then.isdigit():
        return False
    return then != NOWHERE


def _part_reads(words):
    """True where the command WORDS, one part of a line, runs a reader with
    no argument that makes it write or run."""
    while words and "=" in words[0]:
        words = words[1:]
    if not words:
        return True
    # A program named by a relative path, such as `bin/test`, is the
    # repository's own, whatever its last name.
    if "/" in words[0] and not words[0].startswith("/"):
        return False
    program = os.path.basename(words[0])
    if program not in READERS:
        return False
    if program == "git":
        rest = words[1:]
        while rest and rest[0].startswith("-"):
            rest = rest[2:] if rest[0] in GIT_VALUED else rest[1:]
        return bool(rest) and rest[0] in GIT_READERS
    banned = WRITING.get(program, ())
    return not any(w == b or w.startswith(b) for w in words[1:] for b in banned)


def _command_reads(text):
    """Whether the `Bash` command TEXT only reads, guessed from its words: a
    line split at each newline and each join, each part a reader by
    `_part_reads`, with no redirection that writes a file. A here-document's
    lines are parts of their own. A command that cannot be split into words,
    or holds none, is no read."""
    lexer = shlex.shlex(text.replace("\n", " ; "), posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    try:
        words = list(lexer)
    except ValueError:
        return False
    if not words:
        return False
    part = []
    for at, word in enumerate(words):
        then = words[at + 1] if at + 1 < len(words) else ""
        if _writes(word, then):
            return False
        if word in JOINS:
            if not _part_reads(part):
                return False
            part = []
        else:
            part.append(word)
    return _part_reads(part)


def _reads(one):
    """Whether the call ONE of a batch only reads. A call of another shape
    raises, and so does a `Bash` call whose `command` is not a string."""
    tool = one["tool_name"]
    if tool in READ_TOOLS:
        return True
    if tool != "Bash":
        return False
    # A `command` that is not a string raises at its first use.
    return _command_reads(one["tool_input"]["command"])


def _count(path):
    """The run's length the file at PATH holds, or 0 where it holds no
    number, is a link or is not there."""
    if os.path.islink(path):
        return 0
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read().strip()
    except OSError:
        return 0
    return int(text) if text.isdigit() else 0


def _forget(path):
    """Remove the file at PATH, a link as a link, where it stands."""
    try:
        os.remove(path)
    except FileNotFoundError:
        pass


def _keep(reads, path, count):
    """Write COUNT to the file at PATH in the directory READS, made where it
    is not there. Raise `OSError` where READS is a link or cannot be made.
    The file there is removed first, a link as a link, and the new one is
    opened with `O_EXCL`, which refuses a file or a link that stands at the
    path by then, so the write never follows a link."""
    try:
        os.mkdir(reads)
    except FileExistsError:
        pass
    if os.path.islink(reads):
        raise OSError("a link: " + reads)
    _forget(path)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    with os.fdopen(os.open(path, flags, 0o600), "w", encoding="utf-8") as f:
        f.write(str(count) + "\n")


def _prune(reads, now):
    """Remove each file in READS whose last change is older than `AGE` at
    NOW. A link is removed as a link; a removal that fails leaves that
    file."""
    cutoff = now - AGE
    try:
        with os.scandir(reads) as found:
            stale = [
                e.path
                for e in found
                if not e.is_dir(follow_symlinks=False)
                and e.stat(follow_symlinks=False).st_mtime < cutoff
            ]
    except OSError:
        return
    for path in stale:
        try:
            os.remove(path)
        except OSError:
            pass


def main():
    """Print the `PostToolBatch` object that hands the crafter `LINE` where
    the payload on stdin makes a crafter's run of single reads `RUN` long,
    and nothing otherwise. A payload that is not a JSON object, or a field
    of another shape, raises here or returns, and the `__main__` block turns
    every raise into exit 0."""
    payload = json.load(sys.stdin)
    if payload.get("agent_type") != CRAFTER:
        return
    calls, agent, cwd = payload["tool_calls"], payload["agent_id"], payload["cwd"]
    # An `agent_id` or a `cwd` that is not a string raises at its test.
    if not NAMEABLE.fullmatch(agent):
        return
    # A relative `cwd` would be read against wherever the harness started
    # this process, not where the crafter works.
    if not os.path.isabs(cwd):
        return
    alone = len(calls) == 1 and _reads(calls[0])
    sys.path.insert(0, LIB)
    import optin

    common = optin.git_common_dir(optin.repo_root(cwd))
    if not common:
        return
    reads = os.path.join(common, READS_DIR)
    path = os.path.join(reads, agent)
    if not alone:
        # A link at `READS_DIR` can name a directory outside the clone, and
        # the removal would reach a file there.
        if not os.path.islink(reads):
            _forget(path)
        return
    count = _count(path) + 1
    _keep(reads, path, count)
    _prune(reads, time.time())
    if count != RUN:
        return
    said = {
        "hookSpecificOutput": {
            "hookEventName": "PostToolBatch",
            "additionalContext": LINE,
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
