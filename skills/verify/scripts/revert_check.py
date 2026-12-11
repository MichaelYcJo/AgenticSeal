#!/usr/bin/env python3
"""Show a new case red against the code before a change: write the paths the
change changed as the commit before it holds them, run the cases, and put the
paths back from HEAD.

    agentic red --from <commit> --tests "<command>" [--timeout S] <path>...

A case that holds code which stood before the change is shown able to fail
by this command (contract rule 15); a unit the change adds is shown so by
`agentic mutate`, since no case of a unit that did not stand can fail for
any reason but its import. Run by hand, the sequence is three git commands
and a run, and each has been seen to go wrong: a list in an unsplit variable
ran the case at HEAD, and a red that was the case's import failing read as
the case noticing the change (#1926).

`<path>` is a file or a directory of the worktree the command starts in, and
`--tests` runs there. `--tests` is one command, split into words and run with
no shell, read and refused as `agentic mutate` reads it
(`mutation_check.py#command_words`, `#shell_operators`). Before anything is
written it refuses, at exit 2:

  a `--tests` holding a shell's operator outside quotes
  a run of this command that holds the worktree, or one that ended before
    its restore, which the marker below records; the refusal prints the
    commands that put that run's paths back
  a `--from` that names no commit, or one that is no ancestor of HEAD
  a path outside the worktree, or one an uncommitted change touches, an
    untracked file under a named directory among it, since the restore
    writes HEAD's bytes over it
  a file the commit holds and HEAD does not whose write would replace an
    entry of HEAD's, a file HEAD tracks or a directory holding one, that the
    put-back would leave removed: the entry is the one answering to the
    file's name, or the first directory of its path that stands on disk as
    no directory; it is told from HEAD's entries by the device and inode the
    file system gives it, never by spelling, since only the file system
    knows which names it reads as one, by case, by Unicode normalization or
    otherwise; the put-back writes HEAD's entries under the named paths back
    before it removes the commit's files by name, so only HEAD's entry above
    the name under a named path is left standing, and the run goes on there
  a file the commit holds and HEAD does not whose write would replace
    anything else on disk, untracked or ignored, since the run writes over
    it and then removes it, and `git status` lists no ignored file; or a
    name the file system gives no answer for
  a path the commit and HEAD hold alike, which can show nothing of the change
  a set of paths none of which stood at the commit: every case would fail at
    its import whatever the change did

Then the cases run at HEAD; where they fail there, the run measured nothing.
Each path is written as the commit holds it by `git restore
--source=<commit> --worktree`, which also removes a file HEAD holds and the
commit lacks, the cases run again, and each path is put back from HEAD: by
`git restore --source=HEAD --worktree` for the paths HEAD holds, and by
removing each file the commit held and HEAD does not. The paths are back
where `git status` of them lists nothing and no file the commit held and
HEAD does not stands on disk, which is read on disk since `git status`
lists no ignored file; a path that still differs from HEAD after the
restore is `not restored`. The cases run with `PYTHONDONTWRITEBYTECODE=1`,
and the bytecode of each `.py` file the run wrote is removed after each write, as
`agentic mutate` does for its target (`mutation_check.py#clear_bytecode_cache`):
a same-sized source written inside one second reads the other commit's
`.pyc`. The bound, the process group it ends and the signals that end a run
as Ctrl-C does are `agentic mutate`'s (`mutation_check.py#run_cases`).

The last line opens `agentic red: ` and says, with its exit code:

  red              exit 0   the cases pass at HEAD and fail with the paths as
                            the commit holds them
  not red          exit 1   they pass both times, so they do not notice the
                            change
  any other word   exit 2   nothing was measured: a refusal above, the cases
                            failing at HEAD, a run past its bound, a command
                            that could not start, an interrupt, a restore that
                            did not land, or anything else that went wrong

Past argparse's own endings, each of those other words is said on a last
line of this command's, an error of any type among them, one raised while
another ending's line is said included. Every value such a line names, the
marker's path and the short hashes, is read before anything is written, so
once the run has written, git is asked nothing but the write, the put-back
and whether the paths are back: an error that is git's own still ends on
its line.

After `red` or `not red`, the line holds the second run's exit code, the
short hashes of the commit and of HEAD, the count of the named paths that did
not stand at the commit, and the count of HEAD's files the run took out. A
path the cases load that did not stand at the commit fails them at their
import whatever the change did, so where that count is not 0 the line says
so, and whether the red is the case noticing the change is the reader's to
judge from the failing line printed above it. The output printed above the
last line is the cases' own, from the run that decided.

**What it writes.** The work tree's files under the named paths, and one
marker, `<git dir>/agentic-red.json`, where `<git dir>` is what `git
rev-parse --absolute-git-dir` prints: each linked worktree has its own. It
writes no index entry, no stash entry, no ref and no worktree entry, so no
other worktree of the clone reads what it wrote. The marker is created
before the first run and removed once the paths are back; it names the
paths, the commit and the files to remove: those the commit held that HEAD
lacks, and, once a restore did not land, each untracked file the cases left
under the paths, since one was refused at the start and each standing after
was written during the run. A run that ends with no handler running,
`SIGKILL` among the ends, leaves it, and so do a restore that did not land
and an interrupt or an error that leaves the paths not back, as the
paragraph on the put-back above reads it; the last line of each of those
says so. The next start finds it, writes nothing, and
prints the commands that put those paths back; whether a run still holds
them is the reader's to say, since a run in progress leaves the same marker.

**What it does not do.** The git the cases call still reads HEAD and the
worktree's own index, so a case that lists the tracked files sees HEAD's.
A submodule's path is restored as its gitlink alone, and its checkout is not
moved, so the second run reads HEAD's submodule code. Wrong in the direction
of `not red`, the command costs a builder one look at a case; wrong toward
`red`, it lets a case that pins nothing stand, so it refuses wherever it did
not run both runs.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import shlex
import stat
import sys
import time

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

gitcmd = sibling.load("lib/gitcmd.py")
mutation_check = sibling.load("skills/verify/scripts/mutation_check.py")

command_words = mutation_check.command_words

LEAD = "agentic red: "
RED = "red"
NOT_RED = "not red"
REFUSED = "refused"
NO_BASELINE = "no baseline"
NOT_RESTORED = "not restored"
INTERRUPTED = "interrupted"
COULD_NOT_RUN = "could not run"
EXIT = {RED: 0, NOT_RED: 1}

MARKER = "agentic-red.json"
FORMAT = 1


class Refused(Exception):
    """Nothing was written, and why. `commands` are lines printed above the
    refusal, for a reader to run."""

    def __init__(self, why, commands=()):
        super().__init__(why)
        self.commands = list(commands)


class NotRestored(Exception):
    """A path still differs from HEAD after the restore. `commands` put it
    back, and `remove` is what the marker names to remove for the next
    start."""

    def __init__(self, why, commands, remove=()):
        super().__init__(why)
        self.commands = list(commands)
        self.remove = list(remove)


class Plan:
    """What a run writes, read before it writes anything.

    `top` is the worktree's top; `paths` the named paths from the top, as
    git spells them; `commit` and `head` full hashes; `absent` the named
    paths no file of which stood at the commit; `at_head` the named paths
    HEAD holds a file under; `only_at_commit` the files the commit holds
    under them and HEAD does not; `taken_out` the count of HEAD's files
    under them the commit lacks; `files` every file either holds there."""

    def __init__(self, **fields):
        self.__dict__.update(fields)


def _git(top, *args):
    return gitcmd.git(top, "--literal-pathspecs", *args)


def _files(top, rev, paths):
    """The files REV holds under PATHS, in git's spelling."""
    if not paths:
        return []
    done = _git(
        top, "ls-tree", "-r", "-z", "--name-only", "--full-tree", rev, "--", *paths
    )
    if done.returncode:
        raise Refused(
            f"`git ls-tree {rev}` exited {done.returncode}: {done.stderr.strip()}"
        )
    return sorted(name for name in done.stdout.split("\0") if name)


def _changed(top, paths, gone=()):
    """Each entry `git status` prints for PATHS, untracked files under them
    among it, then `!! <file>` for each file of GONE that stands on disk and
    `git status` did not list; an entry naming the status itself where git
    exits non-zero. GONE is the files the commit held and HEAD does not:
    `git status` lists no ignored file, so whether the put-back removed one
    HEAD ignores is read on disk."""
    done = _git(
        top, "status", "--porcelain", "-z", "--untracked-files=all", "--", *paths
    )
    if done.returncode:
        return [f"`git status` exited {done.returncode}: {done.stderr.strip()}"]
    entries = [entry for entry in done.stdout.split("\0") if entry]
    return entries + [
        f"!! {rel}"
        for rel in gone
        if f"?? {rel}" not in entries and os.path.lexists(gitcmd.under_root(top, rel))
    ]


def _short(top, rev):
    return _git(top, "rev-parse", "--short", rev).stdout.strip()


def _identity(path):
    """The device and inode of what answers to PATH on disk, a link itself
    and not what it points to; `None` where nothing does. `OSError` where
    the file system gives no other answer for the name."""
    try:
        found = os.lstat(path)
    except FileNotFoundError:
        return None
    return found.st_dev, found.st_ino


def _in_the_way(top, rel):
    """`(entry, identity)` for the one entry on disk the write of REL would
    replace: the first part of REL's path, from the top down, that stands as
    no directory, or REL itself; `None` where nothing stands in its way.
    `OSError` where the file system gives no other answer."""
    parts = rel.split("/")
    for depth in range(1, len(parts) + 1):
        entry = "/".join(parts[:depth])
        try:
            found = os.lstat(gitcmd.under_root(top, entry))
        except FileNotFoundError:
            return None
        if depth == len(parts) or not stat.S_ISDIR(found.st_mode):
            return entry, (found.st_dev, found.st_ino)
    return None


def _under(rel, path):
    """Whether REL is PATH or stands under it, both as git spells them."""
    return rel == path or rel.startswith(path + "/")


def _identities(top, names):
    """The identity of each of NAMES, HEAD's files, and of each directory
    holding one, that stands on disk under TOP."""
    entries = set()
    for rel in names:
        parts = rel.split("/")
        entries.update("/".join(parts[:depth]) for depth in range(1, len(parts) + 1))
    held = set()
    for rel in entries:
        try:
            found = _identity(gitcmd.under_root(top, rel))
        except OSError:
            continue
        if found is not None:
            held.add(found)
    return held


def planned(cwd, commit, paths):
    """The `Plan` for PATHS, named from CWD, at COMMIT; `Refused` for
    anything that keeps the run from showing the change. Reads git, and asks
    the disk what answers to the names of HEAD's entries and of each file the
    commit holds and HEAD does not; writes nothing."""
    done = gitcmd.git(cwd, "rev-parse", "--show-toplevel")
    if done.returncode:
        raise Refused(f"{cwd} is in no git work tree: {done.stderr.strip()}")
    top = os.path.normpath(done.stdout.strip())
    found = _git(top, "rev-parse", "--verify", "--quiet", f"{commit}^{{commit}}")
    if found.returncode:
        raise Refused(f"--from `{commit}` names no commit of this repository")
    full = found.stdout.strip()
    head = _git(top, "rev-parse", "--verify", "HEAD").stdout.strip()
    if not gitcmd.is_ancestor(top, full, head):
        raise Refused(
            f"{commit} is not an ancestor of HEAD, so its paths are not the code "
            f"before this branch's change"
        )
    named = []
    for path in paths:
        absolute = os.path.abspath(os.path.join(cwd, path))
        # The directories resolved and the last part kept, so a tracked
        # symbolic link is named as itself and not as what it points to.
        real = os.path.join(
            os.path.realpath(os.path.dirname(absolute)), os.path.basename(absolute)
        )
        if not gitcmd.inside(real, os.path.realpath(top)):
            raise Refused(f"{path} is outside the work tree {top}")
        rel = gitcmd.git_path(os.path.relpath(real, os.path.realpath(top)))
        if rel == ".":
            raise Refused(
                f"{path} is the whole work tree, which holds the cases too; name "
                f"the paths the change changed"
            )
        named.append(rel)
    changed = _changed(top, named)
    if changed:
        raise Refused(
            "an uncommitted change touches what it was given, and the run puts "
            "each path back from HEAD, which would take it away: "
            + "; ".join(changed)
            + ". Commit it first"
        )
    for rel in named:
        if _git(top, "diff", "--quiet", full, head, "--", rel).returncode == 0:
            raise Refused(
                f"{rel} is the same at {_short(top, full)} and at HEAD, so the run "
                f"would show nothing of the change; name the paths the change changed"
            )
    at_commit = _files(top, full, named)
    at_head_files = _files(top, head, named)
    absent = [rel for rel in named if not _files(top, full, [rel])]
    if len(absent) == len(named):
        raise Refused(
            f"nothing it was given stood at {_short(top, full)}, so every case "
            f"would fail at its import whatever the change did; a unit the "
            f"change adds is shown red by `agentic mutate`"
        )
    only_at_commit = sorted(set(at_commit) - set(at_head_files))
    at_head = [rel for rel in named if _files(top, head, [rel])]
    # The write from the commit replaces the one entry that stands in the way
    # of each of these, and the put-back first writes HEAD's entries under the
    # named paths back, then removes each of these by its name. Which names
    # the file system reads as one, by case, by Unicode normalization or
    # otherwise, only the file system knows, so the entry is asked of it and
    # compared with HEAD's entries by identity, never by spelling. The run
    # goes on only where that order leaves HEAD's tree standing: where nothing
    # is in the way, or where HEAD's entry stands above the name under a named
    # path, which the restore writes back and the removal cannot reach. Any
    # other entry of HEAD's would be left removed. Anything else is untracked
    # or ignored, since HEAD tracks nothing there and `git status` above lists
    # no ignored file: no commit holds its bytes.
    heads = _identities(top, _files(top, head, ["."]))
    shadowed, standing = [], []
    for rel in only_at_commit:
        try:
            found = _in_the_way(top, rel)
        except OSError as exc:
            raise Refused(
                f"the file system gives no answer for {rel}, a file the commit "
                f"holds and HEAD does not ({type(exc).__name__}: {exc}), so the "
                f"run cannot tell what the commit's file would be written over"
            ) from None
        if found is None:
            continue
        where, identity = found
        said = rel if where == rel else f"{rel} (at {where})"
        if identity not in heads:
            standing.append(said)
        elif where == rel or not any(_under(where, path) for path in at_head):
            shadowed.append(said)
    if shadowed:
        raise Refused(
            "what stands on disk where the commit's file would be written is "
            "HEAD's own, a file HEAD tracks or a directory holding one, which "
            "the run would leave removed: "
            + "; ".join(shadowed)
            + ". Nothing in the work tree needs to move"
        )
    if standing:
        raise Refused(
            "a file the commit holds and HEAD does not would be written where "
            "something stands on disk, untracked or ignored, and the run would "
            "write over it and then remove it: "
            + "; ".join(standing)
            + ". Move it out of the work tree first"
        )
    return Plan(
        top=top,
        marker=_marker_path(top),
        short_commit=_short(top, full),
        short_head=_short(top, head),
        paths=named,
        commit=full,
        head=head,
        absent=absent,
        at_head=at_head,
        only_at_commit=only_at_commit,
        taken_out=len(set(at_head_files) - set(at_commit)),
        files=sorted(set(at_commit) | set(at_head_files)),
    )


def _marker_path(top):
    done = gitcmd.git(top, "rev-parse", "--absolute-git-dir")
    if done.returncode:
        raise Refused(f"git names no git directory for {top}: {done.stderr.strip()}")
    return os.path.join(done.stdout.strip(), MARKER)


def _commands(top, restore, remove):
    """The lines that put a run's paths back from HEAD."""
    lines = []
    if restore:
        lines.append(
            shlex.join(
                [
                    "git",
                    "-C",
                    top,
                    "restore",
                    "--source=HEAD",
                    "--worktree",
                    "--",
                    *restore,
                ]
            )
        )
    if remove:
        lines.append(shlex.join(["git", "-C", top, "clean", "-f", "-x", "--", *remove]))
    return lines


def held(top):
    """`Refused`, with the commands that put its paths back, where a run's
    marker stands in this worktree; `None` where none does."""
    path = _marker_path(top)
    if not os.path.exists(path):
        return None
    try:
        with open(path, encoding="utf-8") as handle:
            meta = json.load(handle)
        commands = _commands(top, meta["restore"], meta["remove"])
        said = (
            f"a run of `agentic red` (pid {meta['pid']}, started {meta['started']}) "
            f"wrote {', '.join(meta['paths'])} as {meta['commit'][:12]} holds them "
            f"and has not put them back: it is running in this worktree, or it "
            f"ended before its restore"
        )
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return Refused(
            f"the marker {path} of an earlier run cannot be read "
            f"({type(exc).__name__}: {exc}); put back what it names from HEAD, "
            f"then delete it"
        )
    return Refused(
        f"{said}. Where no run is going, the commands above put the paths back; "
        f"then delete {path}",
        commands,
    )


def _clear(plan, cwd):
    for rel in plan.files:
        if rel.endswith(".py"):
            mutation_check.clear_bytecode_cache(
                gitcmd.under_root(plan.top, rel), cwd=cwd
            )


def _write_commit(plan, cwd):
    done = _git(
        plan.top, "restore", f"--source={plan.commit}", "--worktree", "--", *plan.paths
    )
    _clear(plan, cwd)
    if done.returncode:
        raise RuntimeError(
            f"`git restore --source={plan.commit}` exited "
            f"{done.returncode}: {done.stderr.strip()}"
        )


def _put_back(plan, cwd):
    """Each path as HEAD holds it, or `NotRestored`."""
    problems = []
    if plan.at_head:
        done = _git(
            plan.top, "restore", "--source=HEAD", "--worktree", "--", *plan.at_head
        )
        if done.returncode:
            problems.append(done.stderr.strip())
    for rel in plan.only_at_commit:
        path = gitcmd.under_root(plan.top, rel)
        try:
            if os.path.lexists(path):
                os.remove(path)
        except OSError as exc:
            problems.append(f"{rel}: {exc}")
            continue
        # The directories the write made for it, deepest first, while empty.
        parts = rel.split("/")[:-1]
        while parts:
            try:
                os.rmdir(gitcmd.under_root(plan.top, "/".join(parts)))
            except OSError:
                break
            parts.pop()
    _clear(plan, cwd)
    # Each file of `only_at_commit` was removed above, or its failure is in
    # `problems`, so `git status` reads the rest.
    left = _changed(plan.top, plan.paths)
    if left or problems:
        # `planned` refused an untracked file under the paths, so each one
        # `git status` lists now was written during the run.
        written = [entry[3:] for entry in left if entry.startswith("?? ")]
        remove = sorted(set(plan.only_at_commit) | set(written))
        raise NotRestored(
            "a path still differs from HEAD after the restore ("
            + "; ".join(left + problems)
            + ")",
            _commands(plan.top, plan.at_head, remove),
            remove,
        )


def red_run(plan, command, *, cwd, timeout):
    """Run COMMAND at HEAD, then with PLAN's paths as its commit holds them,
    and put them back. `(verdict, exit code, output)`, where the verdict is
    `RED`, `NOT_RED`, or a word that measured nothing with its detail in
    place of the exit code.

    `Refused` where a marker stands, before anything runs; `NotRestored`
    where the restore did not land, which replaces whatever the run said."""
    marker = plan.marker
    meta = {
        "format": FORMAT,
        "pid": os.getpid(),
        "started": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "commit": plan.commit,
        "paths": plan.paths,
        "restore": plan.at_head,
        "remove": plan.only_at_commit,
    }
    try:
        handle = os.open(marker, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    except FileExistsError:
        raise held(plan.top) or Refused(f"another run holds {marker}") from None
    with os.fdopen(handle, "w", encoding="utf-8") as stream:
        json.dump(meta, stream)
    try:
        result = _runs(plan, command, cwd, timeout)
    except NotRestored as exc:
        # The marker stays: it is what names the paths to the next start,
        # with each file the run wrote among those to remove.
        meta["remove"] = exc.remove
        with open(marker, "w", encoding="utf-8") as stream:
            json.dump(meta, stream)
        raise
    except BaseException:
        # An interrupt or an error inside the restore can leave the paths as
        # the commit holds them, so the marker goes only where they are back.
        left = _changed(plan.top, plan.paths, plan.only_at_commit)
        if not left:
            os.remove(marker)
        else:
            written = [entry[3:] for entry in left if entry.startswith("?? ")]
            meta["remove"] = sorted(set(plan.only_at_commit) | set(written))
            with open(marker, "w", encoding="utf-8") as stream:
                json.dump(meta, stream)
        raise
    os.remove(marker)
    return result


def _runs(plan, command, cwd, timeout):
    """The two runs and the restore, under the marker `red_run` holds."""
    env = mutation_check._environment()
    verdict, detail, output = mutation_check.run_cases(
        command, cwd=cwd, env=env, timeout=timeout
    )
    if verdict == mutation_check.RED:
        return (
            NO_BASELINE,
            f"the cases fail at HEAD ({mutation_check._exit_of(detail)}), so a "
            f"failure without the change would say nothing of it. Nothing was "
            f"written",
            output,
        )
    if verdict != mutation_check.SURVIVED:
        return (
            verdict,
            f"{detail}; this was the run at HEAD. Nothing was written",
            output,
        )
    try:
        _write_commit(plan, cwd)
        verdict, detail, output = mutation_check.run_cases(
            command, cwd=cwd, env=env, timeout=timeout
        )
    finally:
        _put_back(plan, cwd)
    if verdict == mutation_check.RED:
        return RED, int(mutation_check._exit_of(detail).split()[-1]), output
    if verdict == mutation_check.SURVIVED:
        return NOT_RED, 0, output
    return (
        verdict,
        f"{detail}; this was the run with the paths as the commit holds them, "
        f"and they are back as HEAD holds them",
        output,
    )


def _verdict_line(plan, verdict, code, seconds):
    commit, head = plan.short_commit, plan.short_head
    line = (
        f"{LEAD}{verdict} (exit {code} with the paths as {commit} holds them, "
        f"exit 0 at HEAD {head}; {len(plan.absent)} of {len(plan.paths)} paths "
        f"did not stand at {commit}, and {plan.taken_out} files of HEAD's were "
        f"taken out; {seconds:.1f}s)"
    )
    if verdict == NOT_RED:
        return line + ": the cases pass without the change, so they do not notice it"
    if plan.taken_out:
        return line + (
            f": a file HEAD holds under the paths did not stand at {commit}, so a "
            f"case that loads one fails at its import whatever the change did; "
            f"read the failing line above"
        )
    return line


def _say(line):
    try:
        print(line, flush=True)
    except (OSError, ValueError):
        pass


def main(argv=None) -> int:
    """Run the cases with the paths as a commit holds them, and print the
    verdict last."""
    parser = argparse.ArgumentParser(
        prog="agentic red",
        description=(
            "Show a new case red against the code before a change: write the "
            "paths as --from holds them, run --tests, and put them back from HEAD."
        ),
    )
    parser.add_argument(
        "paths",
        nargs="+",
        metavar="path",
        help="a file or directory the change changed",
    )
    parser.add_argument(
        "--from", dest="commit", required=True, help="the commit before the change"
    )
    parser.add_argument(
        "--tests",
        required=True,
        help='the command the cases run as, e.g. --tests "bin/test tests/test_x.py -q -k y"',
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=mutation_check.DEFAULT_TIMEOUT,
        help=(
            f"seconds each of the two runs is waited for; default "
            f"{mutation_check.DEFAULT_TIMEOUT:g}, 0 removes the bound"
        ),
    )
    args = parser.parse_args(argv)
    if args.timeout < 0:
        parser.error(
            "--timeout takes a non-negative number of seconds, and 0 removes the bound"
        )
    # Past argparse's own endings, every ending but `red` and `not red` is
    # exit 2 under a last line of this command's, whatever type the error
    # that ends the work is, one raised while another ending's line is said
    # among them: an error that left `main` would end the process at exit 1,
    # `not red`'s, or at its own code.
    held_by = []
    try:
        return _measured(args, held_by)
    except BaseException as exc:
        try:
            _say_ended(exc, held_by)
        except BaseException:
            pass
        return 2


def _say_ended(exc, held_by):
    """The last line of an interrupt or of any other error that ended the
    work. HELD_BY holds the marker's path once it was read, before anything
    was written, so the line asks git nothing: the error may be git's own."""
    # `red_run` keeps its marker where the paths are not back.
    kept = bool(held_by) and os.path.exists(held_by[0])
    where = (
        f"the paths are not back as HEAD holds them; the next start prints "
        f"the commands that put them back, then delete {held_by[0]}"
        if kept
        else "the paths hold what HEAD holds"
    )
    if isinstance(exc, KeyboardInterrupt):
        by = f" ({exc.name})" if isinstance(exc, mutation_check.Signalled) else ""
        _say(
            f"{LEAD}{INTERRUPTED}: no verdict{by}. What the run started was "
            f"ended, and {where}."
        )
    else:
        _say(
            f"{LEAD}{COULD_NOT_RUN}: {type(exc).__name__}: {exc}. No verdict, "
            f"and {where}."
        )


def _measured(args, held_by):
    """`main`'s work past argparse: the exit code of a refusal, a verdict or
    a run that measured nothing, each with its last line said. Any other
    ending is raised for `main` to say."""
    command = command_words(args.tests)
    operators = mutation_check.shell_operators(args.tests)
    if not command or operators:
        why = (
            "--tests names no command"
            if not command
            else "--tests holds "
            + ", ".join(
                f"`{op}`".replace("\n", "\\n") for op in dict.fromkeys(operators)
            )
            + " outside quotes, and --tests runs with no shell, so the first "
            "program would get it as an argument. Pass one command"
        )
        _say(f"{LEAD}{REFUSED}: {why}. Nothing was written.")
        return 2

    cwd = os.getcwd()
    started = time.monotonic()
    handlers = mutation_check._end_on_signals()
    try:
        done = gitcmd.git(cwd, "rev-parse", "--show-toplevel")
        if done.returncode == 0:
            refusal = held(os.path.normpath(done.stdout.strip()))
            if refusal:
                raise refusal
        plan = planned(cwd, args.commit, args.paths)
        held_by.append(plan.marker)
        verdict, code, output = red_run(
            plan, command, cwd=cwd, timeout=args.timeout or None
        )
    except Refused as exc:
        for line in exc.commands:
            _say(f"  {line}")
        _say(f"{LEAD}{REFUSED}: {exc}. Nothing was written.")
        return 2
    except NotRestored as exc:
        for line in exc.commands:
            _say(f"  {line}")
        _say(
            f"{LEAD}{NOT_RESTORED}: {exc}. The commands above put the paths back "
            f"from HEAD; then delete {plan.marker}."
        )
        return 2
    finally:
        mutation_check._restore_handlers(handlers)
    if output.strip():
        _say(output.rstrip("\n"))
    if verdict in EXIT:
        _say(_verdict_line(plan, verdict, code, time.monotonic() - started))
        return EXIT[verdict]
    joint = " " if verdict == mutation_check.TIMED_OUT else ": "
    _say(f"{LEAD}{verdict}{joint}{code}")
    return 2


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
