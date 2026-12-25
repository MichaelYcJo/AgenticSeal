#!/usr/bin/env python3
"""Run mutations of one file, each alone, and say whether a case noticed it.

`skills/implement/SKILL.md` asks the builder to break every unit that adds
behaviour, one at a time, and watch a case go red. Typed by hand that is
three acts per mutation -- an edit, a run, an edit back -- and each of them
has been seen to go wrong:

  the break      a pattern that misses by two spaces writes nothing, and the
                 run records a verdict for a mutation never applied
  the run        a stale `.pyc` beside the mutated file makes the interpreter
                 run the previous mutation instead of this one, and a run
                 that hangs runs on unbounded -- one ran for 32 minutes
  the edit back  `git checkout -- <file>` restores the committed state and
                 takes every uncommitted fix in the file with it

So this is the loop as one command:

    agentic mutate <file> --replace OLD NEW --tests "<command>" [--timeout S]
                   [--out DIR]

It refuses a replacement that does not land exactly once, before anything is
run. For a file whose name ends in `.py` it then compiles the mutant with the
builtin `compile` over the bytes the write would put on disk, and refuses one
that does not compile: cases that load the module fail on the syntax error
whatever the unit does, and that red would read as a case noticing the
break. The file as it is is compiled first, and where it does not compile
under the interpreter running this command, no mutant is compiled and the
first line printed says so with that interpreter's version: the cases may
run under another interpreter that reads the file. No other kind of file is
compiled. The compile uses the grammar of the interpreter running `agentic`
and not the cases', so a construct only one of the two accepts is read wrongly
in one direction or the other. It runs the command once against the file as it
is, and goes on only if that passes: a red means a case failed BECAUSE of the break, never because
the command selected nothing or a case was already failing. Then it writes
the break, removes the mutated file's cached bytecode for every interpreter
tag, runs the command with `PYTHONDONTWRITEBYTECODE=1` under a bound, puts
the file back from the copy it wrote first and compares the sha256 of what
it wrote, removes the bytecode again, and prints one verdict line, then the
command's own output. The bound applies to each of the two runs.

  red              exit 0   a case failed against the mutation
  SURVIVED         exit 1   the cases passed, so nothing they run watches it
  no baseline      exit 2   the cases fail without the break; it is never written
  timed out        exit 2   the bound was reached; no verdict
  could not start  exit 2   the command could not be spawned; no verdict
  could not run    exit 2   anything else went wrong; no verdict
  refused          exit 2   nothing was written: OLD does not land once, a
                            .py mutant does not compile, --tests holds a
                            shell's operator, the copy of the original cannot
                            be written, a start refused a left copy, or --out
                            names a directory the call cannot use
  not restored     exit 2   the restore did not land, so the file may hold
                            the break or what the cases wrote; the original's
                            bytes stand in the run's copy, which is kept, and
                            the line names it
  interrupted      exit 2   Ctrl-C, SIGTERM or SIGHUP; the run was ended and
                            the file restored

Exit 2 is everything that measured nothing, so `agentic mutate ... &&
agentic mutate ...` stops at the first unit nothing watches or the first run
that could not say.

**Several mutants in one call.** `--replace OLD NEW` given more than once is
a batch, the instrument for a module's sample of mutants:

    agentic mutate <file> --replace OLD1 NEW1 --replace OLD2 NEW2 ... --tests "<command> -x"

Every pair is checked against the file as it is before anything runs, and
one that does not land exactly once, or a `.py` mutant that does not
compile, refuses the whole batch, naming the pair by its place. The command
then runs once against the file as it is, and each mutant is written alone,
run once and restored, in the order given. One line is printed per pair,
`mutant <n>: <verdict>`, with its seconds; a red adds the cases' exit code,
`mutant <n>: red (exit <N>, <s>s)`, which the command decides nothing from,
and a run with no verdict adds its detail and its output beneath; the output
of a red or a surviving mutant stands in the file `--out` keeps. A
last line counts the verdicts. The exit is 1 where any mutant survived, 2
where none did and a run measured nothing, and 0 where every mutant is red.
A run with no verdict does not stop the batch, but `no baseline`, `not
restored` and `interrupted` do. Stopping each mutant's run at its first
failing case is the tests command's job, not this one's: pass `-x`, pytest's
flag for stopping at the first failure, in `--tests`, and a red mutant then
costs only the cases up to the first one that notices it. One pair is the
single run above, and prints as that run does.

**The bound ends what the run started, not only the process it spawned.**
`subprocess.run`'s timeout kills the direct child, and `bin/test` execs a
runner that starts pytest as a child of its own, so a run bounded that way
leaves the suite running past the verdict, which a case of
`tests/skills/test_mutation_check.py` on a run past the bound measures. On
POSIX the command runs in a session of its own and a timed-out run's whole
process group is killed; so is the group of a run that exited, which ends
whatever the cases left behind. The wait is on the process and the output
goes to a temporary file, so nothing the cases leave can hold the wait open.
Two consequences come with the session. A process that puts itself in yet
another session is outside the group and outlives the kill; the verdict
names that as the bound's limit, without being able to tell whether it
happened. And the terminal's Ctrl-C now reaches this process alone, so the
`KeyboardInterrupt` it raises here is what ends the group, before the
restore. On Windows the direct child is ended, and the verdict says that
anything it started was not: a group kill there needs a job object, and
nobody runs this on Windows to show one works.

**The cache that matters is the mutated file's, and only that one.** CPython
reads a `.pyc` instead of the source whenever the size and the whole-second
mtime it recorded still match, and a same-length mutation written inside one
second is that match. An importer's bytecode is valid for its unchanged
source and is never stale, so clearing `tests/__pycache__` would remove
caches that are right and miss the one that is not. The removal is
`clear_bytecode_cache`, which takes `<stem>.*.pyc` rather than the one name
`importlib.util.cache_from_source` gives: that name is the calling
interpreter's tag, and on one machine `python3` is 3.14 while `bin/test`'s
virtualenv reads 3.13.

**The copy, and what ends a run that no handler sees.** The original is
written to a copy of its own before the baseline run, and every restore of the
run writes the copy's bytes. `skills/verify/scripts/mutation_copy.py` states
where the copy stands, what it holds and how the next start decides one an
ended run left: a `SIGKILL`, an out-of-memory kill or a power loss leaves the
mutant on disk and the copy beside it, and the next `agentic mutate`, on any
file of the same work tree, writes the original back before it reads its own
file and prints a line first. A start refuses, at exit 2 and with nothing
written, where it cannot prove the file holds the ended run's own leaving.
`SIGTERM` and `SIGHUP` end the run as Ctrl-C does, on POSIX, so the file is
restored before anything is printed. Windows has no `SIGHUP`, and a
`SIGTERM` there is raised only from inside the process, so there a run ended
by anything but Ctrl-C is restored by the next start.

**`--out DIR` keeps each mutant's output.** The call writes one file for
each mutant whose run ended, `DIR/mutant-<n>.txt`, holding the line printed
for the mutant and then the run's whole output, and prints what it prints
without the option. `skills/verify/scripts/mutation_output.py` states the
form and what a directory it refuses is.

The only thing it reads from git is where the git directory is, to place the
copy. It writes the copy there and nothing else to git, and to the work tree
it writes the file it is named and, at its start, a file an ended run left
holding a mutant. A start prints one line for each left copy it decides, ahead
of the run's own, and each opens with one word that says what was written:

  restored:      the file held a mutant the copy names, was written back from
                 the copy, and the copy is removed
  refused:       nothing was written to any file; the copy is left, and the
                 line names it. The run does not go on, and the exit is 2
  not restored:  the start wrote that file and the bytes did not land, so it
                 may hold the mutant or part of the original; the copy is
                 kept and the line names it as where the original's bytes
                 stand. The start restores the other copies, and the exit
                 is 2

A start that cannot remove a copy after it wrote a file ends as `could not
run`, after the `restored:` lines of the copies it removed, and names the file
it wrote and the copy that stands.
`skills/implement/SKILL.md` *Commit before a mutation run, and restore from
`agentic mutate`'s copy* keeps the commit a copy that cannot be
read leaves the builder to restore from.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import platform
import shlex
import signal
import subprocess
import sys
import tempfile
import time
import warnings

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

mutation_copy = sibling.load("skills/verify/scripts/mutation_copy.py")
mutation_output = sibling.load("skills/verify/scripts/mutation_output.py")

# Seconds the command is waited for: about twice the slowest legitimate
# mutated run the flow logs record (158 s), and a sixth of the hang that cost
# 32 minutes.
DEFAULT_TIMEOUT = 300.0

RED = "red"
SURVIVED = "SURVIVED"
TIMED_OUT = "timed out"
COULD_NOT_START = "could not start"
REFUSED = "refused"
NOT_RESTORED = "not restored"
INTERRUPTED = "interrupted"
NO_BASELINE = "no baseline"
COULD_NOT_RUN = "could not run"
# The first item a batch yields where the cases pass against the file as it is.
BASELINE = "baseline"

EXIT = {RED: 0, SURVIVED: 1}

# What the bound ends. `strategy` picks one per platform.
GROUP = "process group"
CHILD = "direct child"


def clear_bytecode_cache(path: str, cwd: str | None = None) -> list[str]:
    """Remove any cached bytecode for `path`. Returns what it removed.

    `cwd` is the directory the cases run in. A relative `PYTHONPYCACHEPREFIX`
    is read against it, because CPython joins the prefix as given
    (`importlib._bootstrap_external.cache_from_source`), so the importing
    process resolves it against its own working directory -- the cases', not
    this process's. Cleared from here, a relative prefix names a different
    mirror and the stale `.pyc` stays where the cases read it. `None`
    reads it against this process's directory; an absolute prefix is the
    same from anywhere.

    **This is not housekeeping; without it the run reports a verdict for the
    wrong mutation.** CPython validates a `.pyc` against the source's mtime
    and SIZE, and two mutations of one file are routinely the same number of
    bytes -- `not (host == "example.com")` and `not (flag)` both add six
    characters. Written inside the same mtime granularity, the second one
    loads the first one's bytecode. No hash catches it: the compare in
    `restore` reads the file on disk, which was right, and the interpreter
    did not read it.

    The cases also run with `PYTHONDONTWRITEBYTECODE` (`_environment`). Both
    halves are needed: this one clears what was there before the run, that
    one stops the run creating more.
    """
    stem = os.path.splitext(os.path.basename(path))[0]
    absolute = os.path.abspath(path)
    roots = [os.path.join(os.path.dirname(absolute), "__pycache__")]
    prefix = getattr(sys, "pycache_prefix", None) or os.environ.get(
        "PYTHONPYCACHEPREFIX"
    )
    if prefix:
        if cwd:
            # `os.path.join` keeps an absolute prefix as given, so only a
            # relative one moves.
            prefix = os.path.join(cwd, prefix)
        # `sys.pycache_prefix` mirrors the absolute source tree under itself.
        _drive, tail = os.path.splitdrive(os.path.dirname(absolute))
        roots.append(os.path.join(prefix, tail.lstrip(os.sep).lstrip("/")))
    removed = []
    for root in roots:
        if not os.path.isdir(root):
            continue
        for name in os.listdir(root):
            if name.startswith(stem + ".") and name.endswith(".pyc"):
                os.remove(os.path.join(root, name))
                removed.append(os.path.join(root, name))
    return removed


def restore(path: str, original: bytes, original_sha: str) -> None:
    """Put `original` back and prove it landed, or raise `RuntimeError`.

    A function of its own so the failure path is reachable by a case. The
    defect it exists for is the one four fix passes met by hand in a day: a
    mutation recorded as caught that had never been applied, because the
    pattern missed by two spaces of indentation and nothing compared the
    bytes afterwards. Every verdict taken after a failed restore is measured
    against a file that does not hold the bytes it held before the command
    started: the break, or what the cases wrote. So this raises rather than
    warning, and `_put_back` reports the raise as `NotRestored`.
    """
    with open(path, "wb") as f:
        f.write(original)
    with open(path, "rb") as f:
        back = hashlib.sha256(f.read()).hexdigest()
    if back != original_sha:
        raise RuntimeError(
            f"{path} was not restored: {back} != {original_sha}. Every "
            f"verdict after this point would be measured against a file that "
            f"does not hold the bytes it held before the command started, so "
            f"the run stops here."
        )


def command_words(text, windows=None):
    """The words of the command line `text`: `shlex.split`'s reading, save
    that on Windows a backslash is a character of the word it is in.

    `shlex.split` reads `\\` as an escape, which is a POSIX shell's rule and
    takes every separator out of a Windows path: `C:\\py\\python.exe` comes
    back `C:pypython.exe`, and nothing can start it. There a backslash is
    the path separator, so it is kept, and a quote still groups a word. How
    it errs: on Windows a `\\"` is not an escaped quote. `--tests` is split
    here.

    `windows` defaults to this machine's, and is an argument so both
    readings can be driven from either platform.
    """
    if windows is None:
        windows = os.name == "nt"
    lexer = shlex.shlex(text, posix=True)
    lexer.whitespace_split = True
    lexer.commenters = ""
    if windows:
        lexer.escape = ""
    return list(lexer)


# What a POSIX shell's grammar reads as a separator, a control operator or a
# redirection outside quotes: a newline ends a command as `;` does.
OPERATOR_CHARACTERS = ";&|<>\n"


def shell_operators(text, windows=None):
    """The operators a POSIX shell would read in the command line `text`,
    each run of `OPERATOR_CHARACTERS` once, in order.

    `--tests` is split by `command_words` and run with no shell, so an
    operator reaches the first program as its argument: `a && b` runs `a`
    with `&&` and `b`, and where `a` ignores them the cases never run and
    every mutant reads `SURVIVED` (#1677). This reads the shell's quoting to
    find them: nothing inside single quotes, nothing inside double quotes,
    and, where `windows` is false, not the character after a backslash
    outside single quotes. On Windows a backslash is a path's separator, as
    `command_words` reads it. Blank space at either end of `text`, a final
    newline among it, separates no two commands and is not read:
    `command_words` drops it, so a line a YAML block leaves ending in a
    newline runs as one. `windows` defaults to this machine's.
    """
    if windows is None:
        windows = os.name == "nt"
    text = text.strip(" \t\r\n")
    found, run, quote, i = [], "", None, 0
    while i < len(text):
        char = text[i]
        if quote == "'":
            quote = None if char == "'" else quote
        elif char == "\\" and not windows:
            i += 1
        elif quote == '"':
            quote = None if char == '"' else quote
        elif char in "'\"":
            quote = char
        elif char in OPERATOR_CHARACTERS:
            run += char
            i += 1
            continue
        if run:
            found.append(run)
            run = ""
        i += 1
    if run:
        found.append(run)
    return found


class Refused(Exception):
    """The mutation was not written, and why."""


class NotRestored(Exception):
    """The restore did not land, so the file may hold the break or what the
    cases wrote. The run's copy is kept, and `copy` is its path, where the
    original's bytes stand."""

    copy = None


class Signalled(KeyboardInterrupt):
    """A `SIGTERM` or a `SIGHUP`, raised as Ctrl-C is, so one `except` ends
    the run the same way. `name` is the signal's."""

    def __init__(self, name):
        super().__init__(name)
        self.name = name


def mutated(text: str, old: str, new: str, path: str) -> str:
    """`text` with `old` replaced by `new`, or `Refused` before any write.

    Exactly once. A pattern that lands nowhere is the edit that silently did
    not happen, and one that lands twice breaks two units at once, so the
    verdict cannot say which of them a case caught."""
    if not old:
        raise Refused("OLD is empty, so there is nothing to replace")
    if old == new:
        raise Refused(
            "NEW is identical to OLD, so the file would not change and every "
            "run would read SURVIVED for a mutation nobody made"
        )
    count = text.count(old)
    if count != 1:
        raise Refused(
            f"OLD occurs {count} times in {path}; it must occur exactly once. "
            f"Nothing was written. Widen OLD until it names one place."
        )
    return text.replace(old, new, 1)


def compile_error(source: bytes, path: str) -> str | None:
    """`line N: <message>` where `source` does not compile, `None` where it does.

    The builtin `compile` over bytes, not `ast.parse`: the compiler also
    refuses a module-level `return`, a top-level `break` and a `nonlocal`
    with no binding, which `ast.parse` accepts, and the bytes are what the
    write would put on disk, so a byte-order mark reads as it would from the
    file. `dont_inherit=True` keeps this script's own `from __future__ import
    annotations` out of the compile: under 3.12 and 3.13 that flag refuses a
    named expression in an annotation, which a target holding no such import
    compiles. Warnings are silenced so the verdict stays the first line
    printed. A null byte's error carries no line, and the text then names
    none."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            compile(source, path, "exec", dont_inherit=True)
        except SyntaxError as exc:
            return f"line {exc.lineno}: {exc.msg}" if exc.lineno else exc.msg
    return None


def compiled(path: str, original: bytes, afters, numbered: bool) -> str:
    """Compile a `.py` file's mutants before anything is written or run.

    `Refused` for the first mutant that does not compile, naming its pair by
    its place where `numbered`: the cases would fail on the syntax error
    whatever the unit does, and that red would read as a case noticing the
    break. A file that does not compile as it is under this
    interpreter may still run under the cases' own, so its mutants are not
    compiled, and the clause returned says so for the first line printed;
    `""` otherwise, and for any file whose name does not end in `.py`."""
    if not path.endswith(".py"):
        return ""
    error = compile_error(original, path)
    if error:
        return (
            f"no mutant was compiled, because {path} does not compile as it is "
            f"under Python {platform.python_version()} ({error})"
        )
    for number, after in enumerate(afters, 1):
        error = compile_error(after.encode("utf-8"), path)
        if error:
            place = f"pair {number}: " if numbered else ""
            raise Refused(
                f"{place}the mutant does not compile ({path}, {error}), so the "
                f"cases would fail on that error whatever the unit does. "
                f"Nothing was written and the cases did not run."
            )
    return ""


def strategy(os_name: str) -> str:
    """What the bound ends on this platform. Takes the platform as an
    argument so the Windows half is pinned from any machine (contract rule 13)."""
    return CHILD if os_name == "nt" else GROUP


def timed_out_detail(timeout: float, how: str) -> str:
    """The verdict's text for a run the bound ended, saying what it ended."""
    if how == GROUP:
        return (
            f"after {timeout:g}s: no verdict. The command's whole process group "
            f"was ended, so nothing it started outlives this line unless it "
            f"put itself in a session of its own"
        )
    return (
        f"after {timeout:g}s: no verdict. Only the command's own process was "
        f"ended; anything it started was not ended and may still be running"
    )


def _wait(proc: subprocess.Popen, timeout: float | None):
    """The one wait, a function of its own so a case can interrupt it.

    On the process and not on a pipe. A process the cases started can hold a
    pipe open after they exit, and a wait on the pipe then reads a run that
    finished red at once as one that never returned."""
    return proc.wait(timeout=timeout)


def _end(proc: subprocess.Popen, how: str) -> None:
    """End what the run started and reap it.

    The group on POSIX: `bin/test` execs a runner that starts pytest as a
    child of its own, so ending the direct child alone leaves the suite
    running past the verdict. Called after a normal exit too, so what
    the cases left in the group goes with them. A group already gone is not
    an error: the command can finish between the bound and the kill."""
    if how == GROUP:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    else:
        # A no-op once the process has been reaped: `Popen.send_signal`
        # checks `returncode` first.
        proc.kill()
    proc.wait()


def run_cases(
    command: list[str],
    *,
    cwd: str,
    env: dict,
    timeout: float | None,
    how: str | None = None,
):
    """Run the cases once. `(verdict, detail, output)`.

    On POSIX the command runs in a session of its own, which is what lets the
    bound end everything it started. It also takes the command out of the
    terminal's process group, so a Ctrl-C reaches this process alone; the
    `KeyboardInterrupt` arm below is what passes it on, before the restore.

    The output goes to a temporary file rather than a pipe, so nothing the
    cases leave behind can hold this process's wait open. It is decoded with
    `errors="replace"`: the cases' output is shown, not trusted to be UTF-8."""
    how = how or strategy(os.name)
    with tempfile.TemporaryFile("w+", encoding="utf-8", errors="replace") as sink:
        try:
            proc = subprocess.Popen(
                command,
                cwd=cwd,
                env=env,
                stdout=sink,
                stderr=subprocess.STDOUT,
                start_new_session=how == GROUP,
            )
        except OSError as exc:
            # Named from the command, not from the error's text: on Windows
            # the `FileNotFoundError` `Popen` raises carries no filename, and
            # its text says *the system cannot find the file specified*
            # without saying which.
            program = exc.filename or command[0]
            return COULD_NOT_START, f"{program}: {type(exc).__name__}: {exc}", ""
        try:
            _wait(proc, timeout)
        except subprocess.TimeoutExpired:
            _end(proc, how)
            sink.seek(0)
            return TIMED_OUT, timed_out_detail(timeout, how), sink.read()
        except KeyboardInterrupt:
            _end(proc, how)
            raise
        _end(proc, how)
        sink.seek(0)
        output = sink.read()
    if proc.returncode != 0:
        return (
            RED,
            f"the cases failed against the mutation (exit {proc.returncode})",
            output,
        )
    return (
        SURVIVED,
        "the cases passed against the mutation, so nothing they run watches this unit",
        output,
    )


def mutation_run(
    path: str,
    old: str,
    new: str,
    command: list[str],
    *,
    cwd: str,
    timeout: float | None = DEFAULT_TIMEOUT,
):
    """Run the cases against the file as it is, then write one mutation, run
    them again, and restore. `(verdict, detail, output, ran)`, `ran` being
    whether the mutant's run ended: False where the baseline measured nothing.

    `Refused` before any run, a `.py` mutant that does not compile among it;
    `NO_BASELINE` when the cases fail before the write; `NotRestored` when
    the restore did not land, which replaces whatever the run said. A red or
    a SURVIVED carries `compiled`'s clause where the file was not compiled."""
    original, _sha, text = _held(path)
    after = mutated(text, old, new, path)
    uncompiled = compiled(path, original, [after], numbered=False)
    env = _environment()
    copy = _copy_of(path, original, [after])

    try:
        # Every removal is handed `cwd`: a relative `PYTHONPYCACHEPREFIX` names
        # a mirror under the directory the cases import from, not this
        # process's.
        clear_bytecode_cache(path, cwd=cwd)
        # The restore's reach starts here, at the baseline, not at the write:
        # the cases may write the file themselves, and every exit -- an
        # interrupt in the baseline included -- is reported as the file
        # holding the bytes it held before the command started. The compare
        # in `_put_back` restores only bytes that differ, so a baseline that
        # leaves the file alone still writes nothing.
        try:
            refusal = _baseline(command, cwd=cwd, env=env, timeout=timeout)
            if refusal:
                return (*refusal, False)
            with open(path, "wb") as f:
                f.write(after.encode("utf-8"))
            # Again after the write: the baseline's cases may have written the
            # original's `.pyc`, which a same-length break matches.
            clear_bytecode_cache(path, cwd=cwd)
            verdict, detail, output = run_cases(
                command, cwd=cwd, env=env, timeout=timeout
            )
            if uncompiled and verdict in EXIT:
                detail = f"{detail}; {uncompiled}"
            return verdict, detail, output, True
        finally:
            _put_back(path, copy, cwd)
    finally:
        copy.end()


def batch_run(
    path: str,
    pairs,
    command: list[str],
    *,
    cwd: str,
    timeout: float | None = DEFAULT_TIMEOUT,
):
    """Run the cases once against the file as it is, then once against each
    pair's mutation alone, restoring the file after each. A generator of
    `(verdict, detail, output, seconds)`.

    The first item is the baseline's: `BASELINE` where the cases passed, and
    otherwise the verdict that measured nothing, after which nothing more is
    yielded and no mutant was written. Then one item per pair, in the order
    given. `Refused` comes before any run, naming the first pair that does
    not land exactly once, or after every pair has landed, the first `.py`
    mutant that does not compile; `NotRestored` ends the batch where it
    happens. The baseline's item carries `compiled`'s clause where the file
    was not compiled."""
    original, _sha, text = _held(path)
    afters = []
    for number, (old, new) in enumerate(pairs, 1):
        try:
            afters.append(mutated(text, old, new, path))
        except Refused as exc:
            raise Refused(f"pair {number}: {exc}") from exc
    uncompiled = compiled(path, original, afters, numbered=True)
    env = _environment()
    copy = _copy_of(path, original, afters)

    try:
        clear_bytecode_cache(path, cwd=cwd)
        started = time.monotonic()
        try:
            refusal = _baseline(command, cwd=cwd, env=env, timeout=timeout)
        finally:
            _put_back(path, copy, cwd)
        seconds = time.monotonic() - started
        if refusal:
            yield (*refusal, seconds)
            return
        passed = "the cases pass against the file as it is"
        yield BASELINE, f"{passed}; {uncompiled}" if uncompiled else passed, "", seconds

        for after in afters:
            started = time.monotonic()
            try:
                with open(path, "wb") as f:
                    f.write(after.encode("utf-8"))
                result = run_cases(command, cwd=cwd, env=env, timeout=timeout)
            finally:
                # The restore clears the bytecode after it, so the next
                # mutant's run meets none of what this one's cases wrote.
                _put_back(path, copy, cwd)
            yield (*result, time.monotonic() - started)
    finally:
        copy.end()


def _held(path: str):
    """The file's bytes, their sha256 and their text, read once before any
    write; `Refused` for a file that is not UTF-8."""
    with open(path, "rb") as f:
        original = f.read()
    original_sha = hashlib.sha256(original).hexdigest()
    try:
        text = original.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise Refused(f"{path} is not UTF-8 text ({exc}); nothing was written") from exc
    return original, original_sha, text


def _copy_of(path: str, original: bytes, afters):
    """The run's copy, written and locked before anything runs; `Refused`
    naming the place where it cannot be written, or where another run holds
    the target."""
    mutants = [mutation_copy.sha256(after.encode("utf-8")) for after in afters]
    try:
        return mutation_copy.Copy.create(path, original, mutants)
    except mutation_copy.Unwritable as exc:
        raise Refused(
            f"the copy of the original could not be written: {exc}. Nothing "
            f"was written to {path} and the cases did not run."
        ) from exc


def _environment() -> dict:
    """The cases' environment.

    Both halves of the bytecode step: the removal takes what was there
    before the run, and the variable stops the run writing more. The removal
    is repeated after the restore for a command that builds its own
    environment and writes the mutant's `.pyc` anyway."""
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return env


def _baseline(command, *, cwd, env, timeout):
    """The run against the file as it is: `None` where the cases passed, and
    otherwise `(verdict, detail, output)` saying why nothing was measured.

    The cases must pass against the file as it is first. Otherwise a failure
    under the mutation says nothing about the mutation: a `-k` that selects
    nothing exits 5, a mistyped module exits 4, a case already failing exits
    1, and each would read `red` -- *a case watches this unit* -- for a unit
    no case ran against."""
    before, detail, output = run_cases(command, cwd=cwd, env=env, timeout=timeout)
    if before == RED:
        # The baseline's own exit: pytest's 5 and 4 are what tell a mistyped
        # `-k` from a failing case.
        return (
            NO_BASELINE,
            f"the cases fail against the file as it is ({_exit_of(detail)}), so a failure "
            f"under the mutation would say nothing about it. The break was "
            f"never written",
            output,
        )
    if before != SURVIVED:
        # A sentence of its own, so it reads as the verdict's and not as the
        # last clause of the detail's.
        return (
            before,
            f"{detail}. This was the run against the file as it is, before "
            f"the mutation was written",
            output,
        )
    return None


def _exit_of(detail: str) -> str:
    """`exit N`, from the `(exit N)` that `run_cases` ends a red's detail with."""
    return detail[detail.rfind("(exit ") + 1 : detail.rfind(")")]


def _put_back(path: str, copy, cwd: str) -> None:
    """Restore the file from the copy's bytes where it differs, then remove its
    bytecode; `NotRestored` where the restore did not land, and the copy is
    then kept.

    The bytes written are the ones after the copy's first line, read from the
    file, and the compare is against the sha256 the run took before it wrote
    the copy, so a copy that came out wrong ends here and not at a later
    start."""
    original_sha = copy.original_sha
    try:
        # Only over bytes that differ. A write that never reached the file
        # -- it was read-only before the command started -- leaves nothing
        # to put back, and a restore tried anyway raises the same error
        # and reads `not restored` over the original. A
        # file that cannot be read, or that the cases removed, differs.
        try:
            with open(path, "rb") as f:
                on_disk = hashlib.sha256(f.read()).hexdigest()
        except OSError:
            on_disk = None
        if on_disk != original_sha:
            restore(path, copy.original_bytes(), original_sha)
    except RuntimeError as exc:
        copy.kept = True
        raise _not_restored(str(exc), copy) from exc
    except BaseException as exc:
        # A write that raised -- the cases made the file read-only or
        # removed its directory, or a second Ctrl-C landed inside the
        # write -- is a restore that did not land as surely as a hash
        # that differs.
        copy.kept = True
        raise _not_restored(
            f"{path} was not restored: writing it back raised "
            f"{type(exc).__name__}: {exc}.",
            copy,
        ) from exc
    clear_bytecode_cache(path, cwd=cwd)


def _say(line: str) -> None:
    """Print where the output can still be written: a host that ended the run
    by closing its terminal leaves no place for the line."""
    try:
        print(line, flush=True)
    except (OSError, ValueError):
        pass


def _end_on_signals() -> dict:
    """Make a `SIGTERM` or a `SIGHUP` end the run as Ctrl-C does, on POSIX and
    from the main thread: the handler raises `Signalled`, which `run_cases`
    and `main` read as `KeyboardInterrupt`, so what the run started is ended
    and the file restored before anything is printed. The handlers the process
    had are returned for `_restore_handlers`. Windows has no `SIGHUP`, and a
    `SIGTERM` there is raised only from inside the process, so a run ended
    there by anything but Ctrl-C is restored by the next start."""
    held = {}
    if os.name == "nt":
        return held
    for name in ("SIGTERM", "SIGHUP"):
        number = getattr(signal, name, None)
        if number is None:
            continue

        def handler(received, frame, name=name):
            raise Signalled(name)

        try:
            held[number] = signal.signal(number, handler)
        except ValueError:
            # Not the main thread: the process's own handlers stand.
            return held
    return held


def _restore_handlers(held: dict) -> None:
    for number, handler in held.items():
        signal.signal(number, handler)


def _not_restored(message: str, copy) -> NotRestored:
    error = NotRestored(message)
    error.copy = copy.path
    return error


def main(argv=None) -> int:
    """Run one mutation from the command line and print its verdict."""
    parser = argparse.ArgumentParser(
        prog="agentic mutate",
        description=(
            "Run one mutation of one unit, or one per --replace pair: write "
            "it, run the cases, restore the file from its copy, and say "
            "whether a case noticed."
        ),
    )
    parser.add_argument("path", help="the file to mutate; any UTF-8 text file")
    parser.add_argument(
        "--replace",
        nargs=2,
        action="append",
        metavar=("OLD", "NEW"),
        required=True,
        help=(
            "literal text, no regex. OLD must occur exactly once or nothing "
            "is written; NEW may be empty. For a .py file, a mutant that does "
            "not compile is refused before anything is written or run. Given "
            "more than once, each pair is "
            "a mutant of one batch: the baseline runs once, then each mutant "
            "once. -x in --tests, pytest's flag for stopping at the first "
            "failure, stops each run there"
        ),
    )
    parser.add_argument(
        "--tests",
        required=True,
        help=(
            "the command the cases run as, e.g. "
            '--tests "bin/test tests/test_x.py -x -q -k y"'
        ),
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help=(
            f"seconds the command is waited for before the run is a `timed "
            f"out` with no verdict; default {DEFAULT_TIMEOUT:g}, 0 removes the bound"
        ),
    )
    parser.add_argument("--cwd", default=None, help="working directory for --tests")
    parser.add_argument(
        "--out",
        default=None,
        metavar="DIR",
        help=(
            "a directory for each mutant's output: mutant-<n>.txt holds the "
            "line printed for the mutant, then the cases' whole output. A "
            "directory that already holds such a file is refused, so name one "
            "of this call's own. The call prints what it prints without it"
        ),
    )
    args = parser.parse_args(argv)
    if args.timeout < 0:
        parser.error(
            "--timeout takes a non-negative number of seconds, and 0 removes "
            "the bound. A negative value ends every run before it starts."
        )
    command = command_words(args.tests)
    if not command:
        parser.error("--tests names no command")
    operators = shell_operators(args.tests)
    if operators:
        named = ", ".join(
            f"`{op}`".replace("\n", "\\n") for op in dict.fromkeys(operators)
        )
        print(
            f"{REFUSED}: --tests holds {named} outside quotes, and --tests runs "
            "with no shell, so the first program would get it as an argument "
            "and the cases after it would never run. Pass one command, or give "
            "the shell the line on purpose: --tests \"sh -c '<command>'\". "
            "Nothing was written.",
            flush=True,
        )
        return 2

    # Before the start, which can write the target from a copy an ended run
    # left: a refusal here leaves the target as it stood.
    if args.out is not None:
        try:
            mutation_output.prepare(args.out)
        except mutation_output.Unusable as exc:
            print(
                f"{REFUSED}: {exc} Nothing was written to {args.path} and the "
                "cases did not run.",
                flush=True,
            )
            return 2

    # A start decides the copies ended runs left before it reads its own
    # target, so a mutant left on disk is never held as the original.
    # Each line is printed once its copy is removed, so an exception after one
    # does not lose it.
    try:
        _left, refused = mutation_copy.start(
            args.path, say=lambda line: print(line, flush=True)
        )
    except Exception as exc:
        # Left to Python, an exception exits 1, which is SURVIVED's code. The
        # start raises where it cannot remove a copy after it wrote a target,
        # so this is `could not run` and not a refusal, which says that
        # nothing was written.
        print(
            f"{COULD_NOT_RUN}: the start could not finish the copies ended runs "
            f"left ({type(exc).__name__}: {exc}). No verdict.",
            flush=True,
        )
        return 2
    if refused:
        return 2

    started = time.monotonic()
    handlers = _end_on_signals()
    try:
        if len(args.replace) > 1:
            results = batch_run(
                args.path,
                args.replace,
                command,
                cwd=args.cwd or os.getcwd(),
                timeout=args.timeout or None,
            )
            try:
                return _report_batch(results, started, args.out)
            finally:
                # Closed here and not left to the garbage collector, so the
                # copy is released before anything more is printed.
                results.close()
        verdict, detail, output, ran = mutation_run(
            args.path,
            args.replace[0][0],
            args.replace[0][1],
            command,
            cwd=args.cwd or os.getcwd(),
            timeout=args.timeout or None,
        )
    except Refused as exc:
        print(f"{REFUSED}: {exc}", flush=True)
        return 2
    except NotRestored as exc:
        print(
            f"{NOT_RESTORED}: {exc} The original's bytes stand in the copy "
            f"{exc.copy}, after its first line; restore the file from them, "
            f"and remove the copy once it holds what it should.",
            flush=True,
        )
        return 2
    except KeyboardInterrupt as exc:
        # Reached after `run_cases` ended what it started, and after the
        # `finally` of `mutation_run` or `batch_run` put back any bytes that
        # differ from the ones the copy holds: the break, or what the cases
        # wrote, in the baseline as well as in a mutant's run. A restore that
        # fails raises `NotRestored` instead, which is reported above. So the
        # sentence below is true wherever the interrupt lands. A signal's
        # name is said where one ended the run, and a host that closed the
        # terminal may leave nowhere to say it.
        by = f" ({exc.name})" if isinstance(exc, Signalled) else ""
        _say(
            f"{INTERRUPTED}: no verdict{by}. What the run started was ended, "
            f"and {args.path} holds the bytes it held before the command "
            f"started."
        )
        return 2
    except Exception as exc:
        # Anything else measured nothing. Left to Python, an uncaught
        # exception exits 1, which is SURVIVED's code, so a mistyped path or
        # a cache that could not be removed would read as "nothing watches
        # this unit". The file was restored on the way out, or
        # `NotRestored` above would have been raised instead.
        print(
            f"{COULD_NOT_RUN}: {type(exc).__name__}: {exc}. No verdict.",
            flush=True,
        )
        return 2
    finally:
        _restore_handlers(handlers)
    line = _line(verdict, detail, time.monotonic() - started)
    if args.out is not None and ran:
        try:
            mutation_output.write(args.out, 1, line, output)
        except OSError as exc:
            # The target was restored when `mutation_run` returned. Left to
            # Python, the error exits 1, which is SURVIVED's code.
            print(
                f"{COULD_NOT_RUN}: {type(exc).__name__}: {exc}. No verdict.",
                flush=True,
            )
            return 2
    print(line, flush=True)
    if output.strip():
        print(output.rstrip("\n"), flush=True)
    return EXIT.get(verdict, 2)


def _line(verdict: str, detail: str, seconds: float, lead: str = "") -> str:
    """One printed verdict. `timed out after 300s: ...` reads as one phrase;
    the others are a word and what it means."""
    joint = " " if verdict == TIMED_OUT else ": "
    return f"{lead}{verdict}{joint}{detail} ({seconds:.1f}s)"


def _report_batch(results, started: float, out: str | None = None) -> int:
    """Print a batch as it runs, one line per mutant, and return its exit.

    A red or a SURVIVED is one line, because thirty of them with the cases'
    output each would bury the one that matters; a run that measured nothing
    says why and shows its output. Where `out` names a directory, each
    mutant's file is written as its result arrives, before its line is
    printed, so an end that cuts the batch leaves the files of the runs that
    had ended. A file that cannot be written ends the call at `could not run`,
    with the target restored."""
    first = next(results)
    if first[0] != BASELINE:
        verdict, detail, output, seconds = first
        print(_line(verdict, detail, seconds), flush=True)
        if output.strip():
            print(output.rstrip("\n"), flush=True)
        return 2
    print(_line(*first[:2], first[3]), flush=True)
    verdicts = []
    for number, (verdict, detail, output, seconds) in enumerate(results, 1):
        verdicts.append(verdict)
        lead = f"mutant {number}: "
        if verdict == RED:
            # The cases' exit code, printed and never decided on: under
            # pytest a 2 is a collection error, and a 1 is a failing case or
            # an import error raised inside one.
            line = f"{lead}{verdict} ({_exit_of(detail)}, {seconds:.1f}s)"
        elif verdict == SURVIVED:
            line = f"{lead}{verdict} ({seconds:.1f}s)"
        else:
            line = _line(verdict, detail, seconds, lead)
        if out is not None:
            mutation_output.write(out, number, line, output)
        print(line, flush=True)
        if verdict not in (RED, SURVIVED) and output.strip():
            print(output.rstrip("\n"), flush=True)
    red, survived = verdicts.count(RED), verdicts.count(SURVIVED)
    print(
        f"agentic mutate: {len(verdicts)} mutants, {red} red, {survived} "
        f"SURVIVED, {len(verdicts) - red - survived} with no verdict "
        f"({time.monotonic() - started:.1f}s)",
        flush=True,
    )
    if survived:
        return 1
    return 0 if red == len(verdicts) else 2


if __name__ == "__main__":
    # A console that cannot encode what this prints kills it with stdout
    # empty; `lib/console.py` owns the reasoning behind these lines.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)
    sys.exit(main())
