"""Each mutant's output, kept in a directory the caller names (#1968).

`skills/verify/scripts/mutation_check.py` prints a red or a surviving mutant
as one line, because thirty of them with the cases' output each would bury
the one that matters. A party that then needs the case that noticed a mutant,
or its failing line, ran that mutant again alone, and the run repeated a
result the batch had held. With `--out <directory>` the batch writes that
output where the caller reads it, and prints what it prints without the
option.

**Place.** `<directory>/mutant-<n>.txt`, `<n>` the mutant's number counted
from 1 in the order of the `--replace` pairs, written without a leading zero.
One pair is mutant 1. The baseline's run has no file.

**Bytes.** UTF-8 text. The first line is the verdict line the call prints for
that mutant, and the whole output of the mutant's run follows it.

**The directory.** `prepare` makes it, with its parents, where it is absent,
and refuses before the baseline runs a path that stands as something other
than a directory, a directory that cannot be made or written, and a
directory that already holds a name in the form above: a call of fewer
mutants would leave the earlier call's files of higher numbers standing, and
they would read as this call's. A relative path is read from the directory
the call starts in, as the target's path is, and not from `--cwd`.
"""

from __future__ import annotations

import os
import re
import tempfile

# The name `write` gives a file, in every number, for `prepare` to refuse.
NAME = re.compile(r"mutant-[1-9][0-9]*\.txt")


class Unusable(Exception):
    """The directory cannot hold this call's files. The message says why."""


def prepare(directory: str) -> None:
    """Make `directory` where it is absent and check that this call can use
    it; `Unusable` otherwise. Writes nothing that stays."""
    if os.path.lexists(directory) and not os.path.isdir(directory):
        raise Unusable(f"--out {directory} stands as something other than a directory.")
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError as exc:
        raise Unusable(f"--out {directory} cannot be made ({exc}).") from exc
    try:
        names = os.listdir(directory)
    except OSError as exc:
        raise Unusable(f"--out {directory} cannot be read ({exc}).") from exc
    held = sorted(name for name in names if NAME.fullmatch(name))
    if held:
        raise Unusable(
            f"--out {directory} already holds {held[0]}, which an earlier call "
            "wrote and which would read as this call's. Name a directory of "
            "this call's own."
        )
    try:
        handle, probe = tempfile.mkstemp(dir=directory, prefix=".agentic-mutate-")
        os.close(handle)
        os.remove(probe)
    except OSError as exc:
        raise Unusable(f"--out {directory} cannot be written ({exc}).") from exc


def write(directory: str, number: int, line: str, output: str) -> str:
    """Write mutant `number`'s file: `line`, then `output`. Returns its path.
    An `OSError` is the caller's, which the call reports as `could not run`."""
    path = os.path.join(directory, f"mutant-{number}.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line + "\n" + output)
    return path
