#!/usr/bin/env python3
"""Run one command with the runner's workflow commands stopped (#1770).

  stop_commands.py <command> [<argument>...]

GitHub's runner reads every line a step's process prints, and takes a line
as a workflow command where it opens with `::` after its leading whitespace
(`::error::...`) or holds `##[<command>` at any index. A step that prints a
value it does not control, a file name, a version, a commit subject or what
`pytest`, `ruff` or `git` print, prints that value into the runner's reader,
and a value holding either spelling is read as a command: an annotation
nobody wrote, a masked string, a `set-output`. `::stop-commands::<token>`
ends that for the rest of the step: the runner reads no command but the one
named `<token>`, which resumes it. The stop lasts to the end of its step.

**The wrapper.** It prints `::stop-commands::<token>` on stdout, runs the
command, prints a line break and `::<token>::`, and exits with the command's
status: its exit code, `128 +` the signal's number where a signal ended it on
POSIX, or 127 where it could not be started (one plain line says so, inside
the stop). The token is 32 lowercase hexadecimal characters from `secrets`,
drawn for this run, and it never reaches the command: the command's
environment holds the queue's path and nothing of the token, so nothing a
step runs or prints can learn it. The command's stderr is joined to its
stdout, because the runner reads the two streams through two readers in no
fixed order, and a line on stderr could stand before the stop line or after
the resume line. The line break before the resume line is always written,
because the runner reads a command only at a line's start, and a last line
with no line break would take the resume line into it and leave the step
stopped. A wrapper killed by a signal prints nothing more, and the stop it
left stands to the step's end.

**The queue.** The plugin's own scripts print workflow commands on purpose,
and inside the stop the runner would show them as text. The wrapper makes an
empty file and names it in `AGENTIC_WORKFLOW_COMMANDS` in the command's
environment. A writer of a workflow command appends the line to that file
(`lib/console.py#emit`) and prints nothing, and the wrapper prints each
queued line after the resume line, in the order written, then removes the
file. Where the variable is unset the writer prints as it always did. Where
the file cannot be made, the wrapper prints one line naming the reason on
stderr, runs nothing and exits 2: running the command without the stop would
let the defect back in silently. A wrapper started where the variable is
already set, inside a wrapped command, prints no stop and no resume line, and
its command queues into the outer queue, because while a stop stands the
runner reads only its own token.

**What it does not stop.** The runner's file commands, `$GITHUB_ENV` and the
others, which are files and no lines of output, and an action a `uses:` step
runs, whose stop would end with its own step. A command's spelling stays
`lib/console.py`'s, the one owner of a workflow command and its escape.

**A step whose output carries a value runs its command through this
wrapper.** A step that is no such step carries `# exempt from stop_commands:
<why>` on the line directly above the line that opens the step with `- `,
indented as that line is, with the reason its output carries no value.
`tests/behaviour/test_every_run_step_runs_through_the_stop.py` reads every
`run:` step of `.github/workflows/*.yml` and of `templates/setup/hygiene.yml`
and refuses a step with neither, and an exemption above a step that runs
through this wrapper.

Standard library only.
"""

import os
import secrets
import subprocess
import sys
import tempfile

QUEUE = "AGENTIC_WORKFLOW_COMMANDS"
# What a command that could not be started exits with, as a shell's `127`.
NOT_STARTED = 127
# What a wrapper that could not make its queue exits with.
NO_QUEUE = 2
CHUNK = 65536


def status_of(code):
    """The wrapper's exit status for a `Popen.returncode`: the code, or
    `128 +` the signal's number where a signal ended the command (a negative
    code on POSIX)."""
    return 128 - code if code < 0 else code


def write(data):
    """DATA, bytes, to stdout, flushed, so the runner reads it when it is
    written."""
    out = getattr(sys.stdout, "buffer", None)
    if out is None:
        sys.stdout.write(data.decode("utf-8", "replace"))
        sys.stdout.flush()
        return
    sys.stdout.flush()
    out.write(data)
    out.flush()


def pump(argv, env):
    """Run ARGV in ENV with its stderr joined to its stdout, pass every byte
    on as it comes, and return the status. A command that cannot be started
    is one plain line and 127."""
    try:
        child = subprocess.Popen(
            argv, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
        )
    except OSError as problem:
        write(f"stop_commands: cannot run {argv[0]}: {problem}\n".encode())
        return NOT_STARTED
    while True:
        chunk = child.stdout.read1(CHUNK)
        if not chunk:
            break
        write(chunk)
    child.stdout.close()
    return status_of(child.wait())


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if not args:
        sys.stderr.write("usage: stop_commands.py <command> [<argument>...]\n")
        return 2
    if os.environ.get(QUEUE):
        # Inside a wrapped command: the outer wrapper's stop stands, and it
        # replays what this command queues.
        return pump(args, os.environ.copy())
    try:
        handle, queue = tempfile.mkstemp(prefix="agentic-workflow-commands-")
        os.close(handle)
    except OSError as problem:
        sys.stderr.write(f"stop_commands: cannot make the queue file: {problem}\n")
        return NO_QUEUE
    token = secrets.token_hex(16)
    write(f"::stop-commands::{token}\n".encode())
    try:
        status = pump(args, {**os.environ, QUEUE: queue})
        write(b"\n::" + token.encode() + b"::\n")
        try:
            with open(queue, "rb") as handle:
                queued = handle.read()
        except OSError:
            queued = b""
        if queued:
            write(queued if queued.endswith(b"\n") else queued + b"\n")
    finally:
        try:
            os.remove(queue)
        except OSError:
            pass
    return status


if __name__ == "__main__":
    # `lib/console.py#STREAMS` owns this answer. The loop is spelt here
    # rather than imported because this file loads nothing of the tree: a
    # module that will not load is one more way for a gate's step to fail
    # before its command runs.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)
    sys.exit(main())
