#!/usr/bin/env python3
"""Writing `trail/gate.md`, the run's one record: `write_gate_file` appends a
run block after a run that passed or that failed only in files that fail at
the base, `write_failed_lines` appends the lines any other run that failed
leaves, and `once_line` and `failed_line` are the lines of a
file read `failing in one run of two`.

`--record <item>` writes `<item>/trail/gate.md`, on either routing answer.
On success it appends one `iadd` block holding `run: <tree> against <base
commit>`, and after it, where the run read a file grown past the guide,
`grew: past <guide>: ` with each such file's path and count (`grew_value`),
then the two lines of a run that failed only at the base, and last
`plugin: <version>`, the release whose gate took the run, where the
copy that ran is not the gated tree's own and its manifest names one
(`lib/fields.py#PLUGIN`, `gate_copy.release`), below the blocks of earlier
runs, assembled and read by `lib/fields.py`, and appends nothing where the
last block names the same commit against the same base, the same files on
the two lines and the same release, or none, as the block would
(`write_gate_file`). Where the run passed
on the command's second run at `HEAD`, one line follows the block for each
file the first run failed, its path in backticks and the word `failing in
one run of two` (`once_line`), outside every block, so no script reads it as
a field. It is the run's one record; `chain_check.py` reads its last block at
the pull request. A run that failed only in the files `gate_on_base.py` reads
appends a run block too: an `on-base:` line names each file the record of the
gate's own run at the base holds failing, and an `on-base-by-hand:` line each
file the caller named after its own run at the base
(`lib/fields.py#ON_BASE`, `#ON_BASE_BY_HAND`). Every other run that fails
appends no run block. Where it read a
file `failing in one run of two`, from either run at `HEAD`, it appends at
the end of the file, which it makes under the same heading where none
stands, one line for each such file: `once_line`'s, then `, in a failed run
at <tree> against <base commit>` (`failed_line`, `write_failed_lines`),
outside every block, and the failure form's last line says the file is not
committed. The inspector reads those lines against the diff, and the pull
request check reads them as prose.
"""

import json
import os
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

gate_pieces = sibling.load("skills/verify/scripts/gate_pieces.py")
gate_compare = sibling.load("skills/verify/scripts/gate_compare.py")

# `lib/fields.py`, which assembles the run block `--record` appends and
# reads the blocks already there.
FIELDS_READER = "lib/fields.py"


def once_line(path):
    """The line `trail/gate.md` holds below a run block for PATH, a file the
    run's first run at `HEAD` failed and its second passed: the path in
    backticks, or, where it holds a backtick or a line break
    (`_left_out`), as JSON writes a string, so the line stays one line;
    then `ONE_OF_TWO`."""
    said = json.dumps(path, ensure_ascii=False) if _left_out(path) else f"`{path}`"
    return f"{said} {gate_compare.ONE_OF_TWO}"


def failed_line(path, tree, base):
    """The line `trail/gate.md` holds for PATH, a file a run that failed
    read `ONE_OF_TWO`: `once_line`'s, then `, in a failed run at <tree>
    against <base>`, the run as a run block's `run:` line spells it, since
    the line stands under no block that names it."""
    return f"{once_line(path)}, in a failed run at {tree} against {base}"


def _held_record(item):
    """(path, text) of `<item>/trail/gate.md`: the text it holds, or a work
    item's heading where no file stands. Raises `Refused` where the file
    cannot be read."""
    # `lib/optin.py#GATE` is `/`-joined; split on `/`, the disk path takes
    # the platform's separator throughout.
    path = os.path.join(item, *sibling.load(gate_pieces.OPTIN).GATE.split("/"))
    try:
        with open(path, encoding="utf-8") as handle:
            return path, handle.read()
    except FileNotFoundError:
        name = os.path.basename(os.path.normpath(item))
        return path, f"# {name} {chr(0x2014)} broad gate\n"
    except (OSError, UnicodeDecodeError) as exc:
        raise gate_pieces.Refused(
            f"agentic gate: {path} could not be read ({exc})"
        ) from exc


def _write_record(item, path, text):
    """Write TEXT to PATH, `<item>/trail/gate.md`. Raises `Refused` where it
    cannot be written."""
    try:
        # `trail/` is made in a thread that has none yet, and never a
        # thread: an `--record` naming no directory is refused at the open.
        if os.path.isdir(item):
            os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError as exc:
        raise gate_pieces.Refused(
            f"agentic gate: {path} could not be written ({exc})"
        ) from exc


def write_failed_lines(item, tree, base, files):
    """Append to `<item>/trail/gate.md`, below the text already there and a
    work item's heading opening a file that was not, one `failed_line` for
    each path of FILES, the files a run that failed read `ONE_OF_TWO`, and
    return its path; None, with nothing written, where FILES is empty. No
    run block is appended: the pull request check takes the last block for
    the newest run recorded. The lines stand outside every block, so no
    reader takes them for a field. Raises `Refused`, and writes nothing,
    where the file cannot be read or written, or where the file as it will
    stand is one the reader refuses at a line."""
    if not files:
        return None
    path, held = _held_record(item)
    lines = "".join(failed_line(name, tree, base) + "\n" for name in files)
    text = held.rstrip("\n") + "\n\n" + lines
    # The file as it will stand is read back: a line the reader refuses, an
    # `iadd` fence nobody closed above these lines among them, is refused at
    # the pull request, and here a person can fix the file.
    fields = sibling.load(FIELDS_READER)
    after = fields.read(text, fields.GATE)
    if after.refusals:
        line, why = after.refusals[0]
        raise gate_pieces.Refused(
            f"agentic gate: {path} was not written: line {line}: {why}"
        )
    _write_record(item, path, text)
    return path


def files_value(paths):
    """The value of an `on-base:` or an `on-base-by-hand:` line for PATHS,
    each in backticks and joined by `, `; None where PATHS is empty."""
    return ", ".join(f"`{path}`" for path in paths) or None


def write_gate_file(
    item, tree, base, grew=None, once=(), plugin=None, on_base=(), by_hand=()
):
    """Append to `<item>/trail/gate.md` one run block, `run: <tree> against
    <base>`, with `grew: <GREW>` after it where GREW, `grew_value`'s, names
    a file, then `on-base: ` with the paths of ON_BASE and `on-base-by-hand:
    ` with those of BY_HAND where either is not empty (`files_value`), and
    `plugin: <PLUGIN>` last where PLUGIN, a release's version,
    `gate_copy.release`'s, is given, below the text already there, a work
    item's heading opening a file that was not, and return its path.
    Directly below the block, one
    `once_line` for each path of ONCE, the files the run's first run at
    `HEAD` failed where its second passed; the lines stand outside every
    block, so no reader takes them for a field. Nothing is appended where the
    last block the file holds names the same run, the same files on those two
    lines and the same release, or none where PLUGIN is None, so one run
    holds one `grew:` line; where the
    two blocks differ in their `plugin:` line the block is appended below,
    since a plugin updated between two runs at one commit leaves the record
    naming a release that no longer composes. Raises `Refused`, and
    writes nothing, where the file cannot be read or written, the run is not
    one the reader reads, or the file as it will stand, the held file where
    nothing is appended, is one the reader refuses at a line or reads with
    another run last."""
    path, held = _held_record(item)
    fields = sibling.load(FIELDS_READER)
    value = f"{tree} against {base}"
    pairs = [(fields.RUN, value)]
    pairs += [(fields.GREW, grew)] if grew else []
    pairs += [(fields.ON_BASE, files_value(on_base))] if on_base else []
    pairs += [(fields.ON_BASE_BY_HAND, files_value(by_hand))] if by_hand else []
    pairs += [(fields.PLUGIN, plugin)] if plugin else []
    try:
        block = fields.assemble(pairs, fields.GATE)
    except ValueError as exc:
        raise gate_pieces.Refused(
            f"agentic gate: {path} was not written: {exc}"
        ) from exc
    runs = fields.read(held, fields.GATE).blocks
    last = runs[-1].fields if runs else {}

    def held_value(key):
        return last[key].value if key in last else None

    same = (
        bool(runs)
        and last[fields.RUN].value == value
        and held_value(fields.PLUGIN) == (plugin or None)
        and held_value(fields.ON_BASE) == files_value(on_base)
        and held_value(fields.ON_BASE_BY_HAND) == files_value(by_hand)
    )
    lines = "".join(once_line(path) + "\n" for path in once)
    text = held if same else held.rstrip("\n") + "\n\n" + block + lines
    # The file as it will stand is read back, the held file itself where its
    # last block already names this run: below a fence nobody closed the
    # block's closer closes that fence and no run reads, and a line the reader
    # refuses is refused at the pull request. Either is refused here, where a
    # person can fix the file.
    after = fields.read(text, fields.GATE)
    if after.refusals:
        line, why = after.refusals[0]
        raise gate_pieces.Refused(
            f"agentic gate: {path} was not written: line {line}: {why}"
        )
    if not after.blocks or after.blocks[-1].fields[fields.RUN].value != value:
        raise gate_pieces.Refused(
            f"agentic gate: {path} was not written: the reader reads no run block "
            "at its end, since a fence above the block hides it"
        )
    if same:
        return path
    _write_record(item, path, text)
    return path


# Appended to the line of a file whose path holds a backtick or a line break,
# which the `grew:` line cannot hold; the path is then written as JSON writes
# a string, so the line stays one line.
LEFT_OUT = (
    "; its path holds a backtick or a line break, so a recorded run leaves it "
    "out of the `grew:` line"
)


def _left_out(path):
    """Whether PATH holds what the `grew:` line cannot: a backtick, which
    ends an entry, or a line break, which ends the line."""
    return any(char in path for char in "`\r\n")


def grew_value(reading):
    """The value of the `grew:` line for READING's grown files, `past
    <guide>: ` then each file's backticked path and count joined by `, `,
    in the reading's order, which is git's; None where no file grew, and
    where every grown file's path is left out (`_left_out`)."""
    entries = [
        f"`{path}` {count}" for path, count, _was in reading.grew if not _left_out(path)
    ]
    if not entries:
        return None
    return f"past {reading.guide}: " + ", ".join(entries)
