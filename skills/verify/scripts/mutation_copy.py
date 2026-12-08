"""The copy of a mutation run's original, and the start's decision of the
copies that ended runs left (#1863).

`skills/verify/scripts/mutation_check.py` writes one break at a time into the
file it is named and puts the original back. Held in the process's memory
alone, that original goes with the process: a `SIGKILL`, an out-of-memory
kill or a power loss between the write and the restore leaves the mutant on
disk, and the next run holds the mutant as the file's original. This module
holds the original outside the process, as one file the next start finds.

**Place.** `<git dir>/agentic-mutate/<name>.copy`, where `<git dir>` is the
path `git rev-parse --absolute-git-dir` prints in the target's directory and
`<name>` is the sha256 hex digest of the target's real path. A linked
worktree has a git directory of its own, so the copies of two worktrees of
one clone stand apart, and the copy is never in the work tree, so a case
that walks a directory does not meet it and no `git add` carries it. Where
git exits non-zero or cannot start, the copy is `<target>.agentic-mutate`,
beside the target, and only a start on that target finds it.

**Bytes.** One line holding a JSON object with no newline inside it, then
`\\n`, then the target's bytes as they were before the command started. The
object's keys are `format`, the number `1`; `target`, the real path;
`original`, the sha256 of the bytes after the first line; and `mutants`, the
sha256 of the bytes each pair's mutant puts on disk, in the order given.

**Life.** The run creates the copy, takes an exclusive lock on it, and writes
and flushes it before the baseline run. The lock is `fcntl.flock` on POSIX
and `msvcrt.locking` over the first byte on Windows, which the operating
system releases when the process ends, `SIGKILL` included. The run removes
the copy once its last restore has landed, and keeps it where a restore did
not.

**The start.** A copy whose lock a start can take belongs to a run that
ended; one it cannot take belongs to a run in progress, which the start
neither reads nor touches. For each copy of an ended run, `start` reads the
first line through `json` and the target's bytes through sha256, and decides
exactly what those facts prove and no more:

  the target holds a mutant the copy names    written back from the copy,
                                              its sha256 compared with
                                              `original`, the copy removed
  the target holds the original               the copy removed, nothing
                                              written
  the target holds anything else, is gone, or
  stands and cannot be read                   `refused:`, the copy left
  the copy cannot be opened, its first line
  is no object of the format above, or its
  bytes do not match `original`               `refused:`, the copy left
  a run is in progress on the same target     `refused:`
  a copy that is gone from its path when the
  start opens it, or that a run ended between
  the open and the lock                       skipped, it is no left copy

Nothing is written to any target until every copy is decided, so a
`refused:` line says that nothing was written to any target. A restore of
a decided copy that does not land prints a `not restored:` line instead: the
start wrote that target, the copy is kept, the other copies are restored and
removed, and the start ends at exit 2. A copy the start cannot remove
raises; where the start wrote that copy's target, the exception names the
target and the copy and no `restored:` line is said for it, since that line
says the copy is removed, and `main` ends as `could not run`. Each other
`restored:` line has been said by then, since a line is said once its copy is
removed. What a
refused copy's target should hold is the judgment of the agent that reads the
refusal. Nothing is restored from git, from any commit, or from any source but
the copy.

**Edges the lock does not close.** A copy is created and locked as two
acts, so a start that lists the directory between them can lock an empty
file and refuses it as a copy it cannot read; it never removes it. On
Windows a file another handle holds open cannot be removed, so a run that
ends while a start holds its copy open fails its removal and ends at `could
not run`, its file restored and its copy left for a start to remove, since the
file holds the original.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

FORMAT = 1
DIRECTORY = "agentic-mutate"
SUFFIX = ".copy"
BESIDE = ".agentic-mutate"


class Unwritable(Exception):
    """The copy could not be written, and where."""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_directory(directory: str) -> str | None:
    """The path `git rev-parse --absolute-git-dir` prints in `directory`, or
    `None` where git exits non-zero or cannot start."""
    gitcmd = sibling.load("lib/gitcmd.py")
    try:
        done = gitcmd.git(directory, "rev-parse", "--absolute-git-dir")
    except gitcmd.Failed:
        return None
    if done.returncode != 0:
        return None
    return done.stdout.strip() or None


def copy_path(target: str) -> str:
    """Where the copy of `target`'s run stands."""
    real = os.path.realpath(target)
    git_dir = git_directory(os.path.dirname(real))
    if git_dir is None:
        return real + BESIDE
    name = sha256(real.encode("utf-8")) + SUFFIX
    return os.path.join(git_dir, DIRECTORY, name)


def _lock(handle) -> bool:
    """Take the exclusive lock without waiting; `False` where another process
    holds it."""
    if os.name == "nt":
        import msvcrt

        handle.seek(0)
        try:
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            return False
        return True
    import fcntl

    try:
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return False
    return True


def _remove(path: str, handle) -> None:
    """Remove the copy and close its handle. Windows will not remove a file
    that is open, so it closes first there."""
    if os.name == "nt":
        handle.close()
        os.remove(path)
        return
    try:
        os.remove(path)
    finally:
        handle.close()


class Copy:
    """The copy a run holds, locked from its creation to its end."""

    def __init__(self, path: str, handle, original_sha: str):
        self.path = path
        self.handle = handle
        self.original_sha = original_sha
        self.kept = False
        self.ended = False

    @classmethod
    def create(cls, target: str, original: bytes, mutants: list[str]) -> Copy:
        """Write, flush and lock the copy of `target`, or raise `Unwritable`
        naming the place. A copy that stands already belongs to another run
        on the target, which `Unwritable` names as well."""
        real = os.path.realpath(target)
        path = copy_path(real)
        original_sha = sha256(original)
        header = json.dumps(
            {
                "format": FORMAT,
                "target": real,
                "original": original_sha,
                "mutants": mutants,
            },
            separators=(",", ":"),
        )
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            # `O_BINARY` exists on Windows alone: without it the descriptor is
            # in text mode there, and each `\n` is written as `\r\n`.
            descriptor = os.open(
                path,
                os.O_CREAT | os.O_EXCL | os.O_RDWR | getattr(os, "O_BINARY", 0),
                0o644,
            )
        except OSError as exc:
            raise Unwritable(
                f"{path} cannot be created ({type(exc).__name__}: {exc})"
            ) from exc
        handle = os.fdopen(descriptor, "r+b")
        try:
            if not _lock(handle):
                raise Unwritable(f"{path} is locked by another run")
            handle.write(header.encode("utf-8") + b"\n" + original)
            handle.flush()
            os.fsync(handle.fileno())
        except BaseException as exc:
            try:
                _remove(path, handle)
            except OSError:
                pass
            if isinstance(exc, OSError):
                raise Unwritable(
                    f"{path} cannot be written ({type(exc).__name__}: {exc})"
                ) from exc
            raise
        return cls(path, handle, original_sha)

    def original_bytes(self) -> bytes:
        """The bytes after the copy's first line, read from the file."""
        self.handle.seek(0)
        return self.handle.read().split(b"\n", 1)[1]

    def end(self) -> None:
        """Remove the copy, or release it where a restore did not land."""
        if self.ended:
            return
        self.ended = True
        if self.kept:
            self.handle.close()
            return
        _remove(self.path, self.handle)


# --- the start --------------------------------------------------------------


def _readable(raw: bytes):
    """`(meta, original)` for a copy's bytes, or a sentence saying why the
    copy cannot be read."""
    first, _newline, original = raw.partition(b"\n")
    try:
        meta = json.loads(first.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        return f"its first line is no JSON ({exc})"
    if not isinstance(meta, dict):
        return "its first line is no JSON object"
    if meta.get("format") != FORMAT:
        return f"its format is {meta.get('format')!r}, and this build reads {FORMAT}"
    mutants = meta.get("mutants")
    if (
        not isinstance(meta.get("target"), str)
        or not isinstance(meta.get("original"), str)
        or not isinstance(mutants, list)
        or not all(isinstance(m, str) for m in mutants)
    ):
        return "its first line lacks `target`, `original` or `mutants` as format 1 holds them"
    if sha256(original) != meta["original"]:
        return "the bytes after its first line are not the bytes `original` names"
    return meta, original


def _unread(path: str, why: str) -> str:
    return (
        f"{path} cannot be read ({why}). It is left where it stands and nothing "
        f"was written. Read it, restore its target from the bytes after its "
        f"first line if it holds them, and remove it."
    )


def _decide(path: str, handle):
    """`(action, line, meta, original)` for one copy whose lock is held:
    `restore`, `remove` or `refuse`."""
    try:
        handle.seek(0)
        raw = handle.read()
    except OSError as exc:
        return "refuse", _unread(path, f"{type(exc).__name__}: {exc}"), None, None
    read = _readable(raw)
    if isinstance(read, str):
        return "refuse", _unread(path, read), None, None
    meta, original = read
    target = meta["target"]
    try:
        with open(target, "rb") as f:
            held = sha256(f.read())
    except OSError as exc:
        return (
            "refuse",
            f"the copy {path} was left by an ended run of {target}, which cannot "
            f"be read now ({type(exc).__name__}: {exc}). The copy is left where it "
            f"stands and nothing was written. The original's bytes follow the "
            f"copy's first line; remove the copy once {target} holds what it "
            f"should.",
            None,
            None,
        )
    if held == meta["original"]:
        return "remove", "", meta, original
    if held in meta["mutants"]:
        return "restore", "", meta, original
    return (
        "refuse",
        f"the copy {path} was left by an ended run of {target}, whose bytes are "
        f"neither the original nor a mutant the copy names. The copy is left "
        f"where it stands and nothing was written. The original's bytes follow "
        f"the copy's first line; remove the copy once {target} holds what it "
        f"should.",
        meta,
        original,
    )


def _candidates(target: str):
    """`(mine, paths)`: where the copy of `target` stands, and every copy a
    start of it decides: the copies directory of its git directory, or, where
    the copy stands beside the target, that one."""
    mine = copy_path(target)
    if mine.endswith(BESIDE):
        return mine, [mine] if os.path.exists(mine) else []
    directory = os.path.dirname(mine)
    try:
        names = sorted(n for n in os.listdir(directory) if n.endswith(SUFFIX))
    except OSError:
        return mine, []
    return mine, [os.path.join(directory, n) for n in names]


def start(target: str, say=None):
    """Decide every copy an ended run left where a start on `target` finds
    one. `(lines, failed)`: the lines of H2, in the order they were said, and
    whether any copy was refused or not restored, in which case the run does
    not go on. `say`, where given, is called with each line as it is made, so
    a failure after a copy was restored and removed does not lose its
    `restored:` line.

    The rule `start` decides by: each copy is taken through four steps, in this
    order, and the first that applies ends that copy's path.

    1. The path is gone when the start opens it: the copy is skipped.
    2. The open fails for any other reason: the copy is refused, whatever the
       reason.
    3. The start cannot take the copy's lock: the copy belongs to a run in
       progress, which the start neither reads nor touches. It is refused
       where it is the copy of the start's own target, and skipped otherwise.
    4. The path no longer names the file the start holds, because the run that
       held it ended between the open and the lock: the copy is skipped.

    A copy that passes all four is one the start holds, and its facts are read
    exactly: a fact that cannot be read, or that is not one the copy names,
    refuses the copy, and each copy that is not refused is decided, whatever
    the input that reached it. The removals and restores follow once none is
    refused.

    A `refused:` line says that nothing was written to any target: every copy
    is decided before the first write. A `not restored:` line says the start
    wrote that target and the bytes did not land; the copy is kept and the
    others are still restored. A copy that cannot be removed raises, and where
    its target was written the exception names the target and the copy."""
    mine, paths = _candidates(target)
    held, plan, lines, failed = [], [], [], False

    def said(line):
        lines.append(line)
        if say is not None:
            say(line)

    try:
        for path in paths:
            try:
                # Closed in `finally`, with the others the start holds.
                handle = open(path, "r+b")  # noqa: SIM115
            except FileNotFoundError:
                continue
            except OSError as exc:
                said(
                    f"refused: the copy {path} cannot be opened "
                    f"({type(exc).__name__}: {exc}). Nothing was written."
                )
                failed = True
                continue
            if not _lock(handle):
                handle.close()
                if path == mine:
                    said(
                        f"refused: a run is in progress on {os.path.realpath(target)}; "
                        f"it holds {path}. Nothing was written."
                    )
                    failed = True
                continue
            # The run that held the copy can end between the open and the lock,
            # and the path then names another run's copy or none: such a copy
            # is no left copy. `os.path.samestat` compares device and file
            # index, which `os.stat` fills on POSIX and on Windows alike.
            try:
                same = os.path.samestat(os.fstat(handle.fileno()), os.stat(path))
            except OSError:
                same = False
            if not same:
                handle.close()
                continue
            held.append((path, handle))
            action, line, meta, original = _decide(path, handle)
            if action == "refuse":
                said(f"refused: {line}")
                failed = True
            plan.append((path, handle, action, meta, original))
        if failed:
            return lines, True
        for path, handle, action, meta, original in plan:
            if action == "restore":
                line = _restore(path, handle, meta, original)
                if line:
                    said(line)
                    failed = True
                    continue
            try:
                _remove(path, handle)
            except OSError as exc:
                if action != "restore":
                    raise
                # H2's `restored:` says the copy is removed, so a target
                # written back whose copy stays is named in what `main` prints
                # as `could not run`, and gets no `restored:` line.
                raise OSError(
                    f"{meta['target']} held a mutant of a run that ended and "
                    f"its original is written back from {path}, but the copy "
                    f"could not be removed ({type(exc).__name__}: {exc})"
                ) from exc
            held.remove((path, handle))
            if action == "restore":
                said(
                    f"restored: {meta['target']} held a mutant of a run that "
                    f"ended; its original is written back from {path}, and the "
                    f"copy is removed."
                )
        return lines, failed
    finally:
        for _path, handle in held:
            handle.close()


def _restore(path: str, handle, meta, original: bytes) -> str:
    """Write `original` over the target and prove it landed: `""`, or the
    `not restored:` line, with the copy left."""
    target = meta["target"]
    try:
        with open(target, "wb") as f:
            f.write(original)
        with open(target, "rb") as f:
            back = sha256(f.read())
    except OSError as exc:
        why = f"writing it raised {type(exc).__name__}: {exc}"
    else:
        if back == meta["original"]:
            return ""
        why = f"it holds {back}, not {meta['original']}"
    return (
        f"not restored: {target} was written from {path} and did not take "
        f"({why}), so it may hold the mutant or part of the original. The copy "
        f"is kept where it stands; the original's bytes follow its first line."
    )
