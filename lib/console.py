"""Where the streams get fixed, and why it is at every entry point.

A script that raises while reading or printing dies with **stdout empty**, and
empty stdout is exactly how the stamp's `agentic stamp --stop` says "nothing to
draw". So the failure mode of every gate in this repository, under a console it
cannot encode to, is a silent pass — the exact condition the gates exist to
end. The same shape costs the `bin/`-wrapped checks their output, and
`chain_check.py` its verdict in CI.

Korean, Japanese and Chinese Windows default to cp949/cp932/cp936 and encode
none of the em dash, arrow or middle dot these files print; a bare `LC_ALL=C`
does the same on POSIX. The English `windows-latest` runner uses cp1252, which
encodes the em dash, so CI does not see the writing half; the reading half
still reaches it (cp1252 decodes every byte to *something*, so a round
record's 🔴 arrives as four other characters, and an open blocking finding
passes).

Three decisions live here, each with the failure it prevents:

**Unconditional, not `if os.name == "nt"`.** Where a stream is already UTF-8
this is a no-op, and branching on the platform would leave the Windows path
proven by nothing while Linux CI runs the other one.

**`stdin` is in the loop.** A payload is where the non-ASCII actually is — the
`Stop` payload `agentic stamp --stop` reads carries the session's own paths, and
one Korean path is enough. That is the only stdin read production takes, and a
raise there draws no stamp.

**`errors` is named.** `TextIOWrapper.reconfigure` resets it to `strict`
whenever `encoding` is given without it, so naming the encoding alone turns a
degradable character into a crash, on `sys.stderr` too, which ships as
`backslashreplace`. A path holding a lone
surrogate must degrade, not take the gate down on its way to reporting
something.

The call sites are each entry point's `__main__`, not this module's import,
because a module that changes the process's streams as a side effect of being
imported would do it to `pytest` too. Every gate is also runnable on its own —
that is how the tests drive them and how anyone debugging one reaches them — so
each carries the call rather than relying on a caller having made it.

Every entry point owes the answer: each tracked `.py` with a module-level
`__main__` block opens its first such block with it, and one that cannot
carries its reason in an exemption above the line
`tests/censuses.py#entry_point` names, as `lib/launch.py` does. An entry
point that reaches `lib/` at import, by importing `lib/sibling.py` and
loading the modules it reads through `sibling.load`, loads this module the
same way, binds it as `console`, and opens the block with
`console.to_utf8()`. `skills/implement/scripts/agentic.py` and
`tests/run_tests.py`, the suite's runner, are two of them. Two kinds of
script spell the loop inline instead, and only these.

- A script that loads nothing from `lib/` at import, because a load of this
  module would be one more load that can fail before the answer.
  `.github/scripts/release_report.py`, `.github/scripts/release_mark.py` and
  `skills/settle/scripts/rules.py` are of this kind: they load the tree's
  modules only when first asked, after the arguments are read, so an absent
  module ends the first and the last in `lib/sibling.py`'s sentence at exit
  2 and `release_mark.py` in its note at exit 0, rather than in a traceback.
- `skills/code-review/scripts/chain_check.py` and
  `skills/code-review/scripts/pr_body.py`, which run their loops before they
  load any module, so that the refusal each prints when one will not load
  does not meet a console's code page.

This command lists every place outside the suite that spells the loop, with
this file among them:

    git grep -l "[.]reconfigure(" -- '*.py' ':!tests' ':!evals/behaviour'

What must not diverge is the ANSWER, which is written down here.

`workflow_command` is the one spelling of a workflow command, `::error::`,
`::warning::` or `::notice::`, and the one owner of its escape: a script that
prints a value in such a line forms the line through it. It reads no
environment variable, so the line is the same wherever it runs. The one
script that does not load this module for it, `.github/scripts/release_mark.py`,
spells the message's escape inline, for the reason it spells the loop above,
and `tests/behaviour/test_the_mark_escapes_as_the_console_does.py` holds the
two spellings equal.

`emit` is the one printer of such a line. Under a wrapped step
(`lib/stop_commands.py`) the runner reads no command the step prints, so a
script that prints a line `workflow_command` or `annotate` returned prints it
through `emit`, which queues it for the wrapper to print after the stop ends.
`.github/scripts/release_mark.py` spells the queue's append inline, for the
reason it spells the escape.

`annotate` is the one spelling of a line a check prints about a file: a
GitHub annotation in CI, a plain line anywhere else. `agentic unverified` and
`chain-check` print through it, and in CI it forms the line through
`workflow_command`. It names the file as git spells it,
`lib/gitcmd.py#git_path`, which it imports when it is called in CI rather
than at the top of this file. A load of this module then reads nothing
beside the standard library, so an entry point that loads it for
`to_utf8()` before it loads `lib/gitcmd.py` meets an absent `gitcmd.py` in
`lib/sibling.py`'s sentence, not in a traceback out of this module.

`plural` is the one spelling of a count a person reads, `1 file` or
`2 files`: `1 files` is the tell that nobody read the output.

`write_output` is the one writer of a step's output to `$GITHUB_OUTPUT`,
which `.github/scripts/tag_release.py` and
`.github/scripts/publish_release_note.py` pass on to the steps after them.
It stands here so that neither script loads the other for it.
"""

import os
import sys

# `lib/` first on `sys.path`, for `annotate`'s import of `lib/gitcmd.py`.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# stderr keeps `backslashreplace`, which is what Python ships it with and what
# makes an undecodable path degrade rather than raise while it is being
# reported.
STREAMS = (("stdin", "replace"), ("stdout", "replace"), ("stderr", "backslashreplace"))


def to_utf8():
    """Put this process's three streams into UTF-8. Idempotent, and a no-op
    where they already are.

    `hasattr` rather than a `None` check, because a stream can be absent (a
    process invoked with stdin closed) or be something without `reconfigure`
    at all — pytest's capture objects are the case the suite meets.
    """
    for name, errors in STREAMS:
        stream = getattr(sys, name, None)
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors=errors)


# The runner ends the command at a line break and a property's value at `,`,
# and unescapes `%25`, `%0D` and `%0A` in the message and in a property, and
# `%3A` and `%2C` in a property alone. `%` goes first, so no escape the later
# ones write is escaped again.
BREAKS = (("%", "%25"), ("\r", "%0D"), ("\n", "%0A"))


def workflow_command(kind, message, path=None, line=None):
    """`::<kind>::<message>`, or `::<kind> file=<path>,line=<line>::<message>`
    where PATH is given: a workflow command, each value escaped as GitHub's
    runner unescapes it, so a value holding `%` or a line break stays one
    message of one line, and none of it is read as a command of its own.
    PATH is taken as it stands, so a caller names it as git spells it. This
    reads no environment variable: the line is a workflow command wherever
    it runs, and `annotate` is the writer that falls back to a plain line."""
    for old, new in BREAKS:
        message = message.replace(old, new)
    where = ""
    if path:
        name = path
        for old, new in (*BREAKS, (":", "%3A"), (",", "%2C")):
            name = name.replace(old, new)
        where = f" file={name},line={line}"
    return f"::{kind}{where}::{message}"


QUEUE = "AGENTIC_WORKFLOW_COMMANDS"


def emit(line, out=print):
    """Print LINE, a line `workflow_command` or `annotate` returned, as
    `lib/stop_commands.py` asks: appended with a line break to the file
    `AGENTIC_WORKFLOW_COMMANDS` names, where it is set and non-empty, so the
    wrapper prints it after the runner's commands resume, and not printed
    here. Otherwise, or where the line is no workflow command (a plain line
    opens with no `::`) or holds a line break, or the append raises
    `OSError`, OUT is called with it, `print` by default, so a caller that
    prints to another stream or into a list passes that. A script that prints
    a line `workflow_command` or `annotate` returned prints it through this."""
    queue = os.environ.get(QUEUE)
    if queue and line.startswith("::") and "\n" not in line and "\r" not in line:
        try:
            with open(queue, "a", encoding="utf-8", newline="") as handle:
                handle.write(line + "\n")
            return
        except OSError:
            pass
    out(line)


def annotate(kind, path, line, message):
    """A GitHub annotation in CI, a plain line anywhere else. In CI the path
    and the message are escaped as GitHub's runner unescapes a workflow
    command (`workflow_command`), so a path holding `,`, `:` or a line break
    stays one property of one line, and no part of it is read as a command
    of its own."""
    if os.environ.get("GITHUB_ACTIONS"):
        # An annotation is matched against the diff by path, and GitHub spells
        # those the way git does. `agentic unverified` passes
        # `unverified_check.py#display_path` output, which is `os.sep`-spelled
        # on purpose -- right for a line a person reads, wrong for this. Live
        # wherever that command runs on a Windows runner.
        from gitcmd import git_path

        return workflow_command(kind, message, git_path(path) if path else None, line)
    return f"{path}:{line}  {message}" if path else message


def plural(count, word, many=None):
    """`1 <word>`, or `<count> <many>` where MANY is given, else
    `<count> <word>s`."""
    if count == 1:
        return f"{count} {word}"
    return f"{count} {many}" if many is not None else f"{count} {word}s"


def write_output(name, value):
    """`name=value` appended to `$GITHUB_OUTPUT` where it is set. A write
    that fails is printed and ignored: the act the output reports on has
    already happened, and a job that went red over its own output would be
    a failed job for nothing."""
    path = os.environ.get("GITHUB_OUTPUT")
    if not path:
        return
    try:
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(f"{name}={value}\n")
    except OSError as problem:
        print(f"could not write {name}={value} to $GITHUB_OUTPUT: {problem}")
