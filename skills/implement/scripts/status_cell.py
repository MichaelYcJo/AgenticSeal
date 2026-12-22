#!/usr/bin/env python3
"""agentic status-cell: write the Status cell of one phase's row of a work
item's `frame/plan.md` *Phases*, so that no party types a pipe of the row.

  agentic status-cell <item> --phase <N> --commit <rev>
  agentic status-cell <item> --phase <N> --deferred <issue>

`<item>` is the work item's directory, and its repository is found as
`agentic open-row` finds it (`open_row.py#top_of`). The table is read through
the reader of `agentic path` (`skills/code-review/scripts/run_path.py`), the
one the preflight's `phases` arm reads it through, and a table that reader
refuses is refused here in its own sentence, whatever phase was named. Only
the cell under the header's `Status` cell in the row of phase `<N>` is
rewritten, and every other byte of the file stays as it stood.

`--commit` writes the commit git resolves `<rev>` to, abbreviated, where git
reads `<rev>` as one commit that HEAD descends from and does not warn that the
name is ambiguous. `--deferred` writes
`deferred #<issue>`. A cell that already holds the value given, the same
commit at another length among them, is left as it stands.

Exit 0: the cell is written or already held the value. Exit 1: a refusal,
with nothing written and each cause on its own stderr line. Exit 2: a file
that cannot be read or written, a directory that is not one, or arguments
argparse refuses. The command makes no commit.
"""

import argparse
import os
import sys

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")

# `lib/sibling.py` loads every other module this command reads. Where it is
# absent, the refusal is its own sentence about itself, spelt here because
# the file that holds the sentence is the one missing.
sys.path.insert(0, LIB)
try:
    import sibling
except ImportError:
    sys.stderr.write(
        "cannot read "
        + os.path.normpath(os.path.join(LIB, "sibling.py"))
        + ", which this command loads. It ships in the plugin beside this "
        "script; a copy of one script taken on its own is not a plugin. "
        "Nothing was read.\n"
    )
    raise SystemExit(2) from None

console = sibling.load("lib/console.py")
optin = sibling.load("lib/optin.py")
gitcmd = sibling.load("lib/gitcmd.py")
BLOCKS = sibling.load("lib/blocks.py")
TABLES = sibling.load("lib/tables.py")
RUN_PATH = sibling.load("skills/code-review/scripts/run_path.py")
OPEN_ROW = sibling.load("skills/implement/scripts/open_row.py")

# The length `git rev-parse --short` starts from; git lengthens it where the
# prefix is shared, and every reader of the cell takes 7 to 40 characters.
SHORT = 9

SAYS = "agentic status-cell: {why}"
CANNOT_READ = "agentic status-cell: {path} could not be read ({why})"
CANNOT_WRITE = "agentic status-cell: {path} could not be written ({why})"
NOT_A_DIRECTORY = "agentic status-cell: {path} is not a directory"
NO_PLAN = "{plan} is not there, so there is no Status cell to write"
NO_TOP = "git names no repository holding the work item ({why})"
NOT_ONE_COMMIT = "git reads `{rev}` as no one commit ({why})"
AMBIGUOUS = (
    "git warns that `{rev}` is ambiguous, so name the commit another way, such "
    "as by its hash"
)
NOT_DESCENDED = "HEAD does not descend from the commit `{rev}` names"
NOT_A_PHASE = "`{phase}` is no phase number of a plan"
NOT_AN_ISSUE = "`{issue}` is no issue number"
NOT_HELD_ONCE = "the `## Phases` table of `{plan}` holds phase {number} {times} times"
WROTE = "agentic status-cell: phase {number}'s Status cell reads {value}"
REPLACED = "{wrote}, in place of {old}"
HELD = "agentic status-cell: phase {number}'s Status cell already reads {value}"


def asked(top, *args):
    """`(completed process, why)` of `git -C TOP <args>`, with git's own
    sentences in English so that one of them can be read."""
    try:
        return gitcmd.git(top, *args, env={"LC_ALL": "C"}), ""
    except gitcmd.Failed as exc:
        return None, exc.line


def said(done):
    """The first line git wrote to stderr, or its exit code."""
    text = (done.stderr or "").strip()
    return text.split("\n")[0] if text else f"git exited {done.returncode}"


def resolved(top, rev):
    """`(commit, short, why)`: the commit REV names in TOP and its
    abbreviation, or `(None, None, why)` where git reads REV as no commit,
    warns that it is ambiguous, or reads a commit HEAD does not descend from."""
    done, why = asked(
        top,
        "-c",
        "core.warnAmbiguousRefs=true",
        "rev-parse",
        "--verify",
        "--end-of-options",
        f"{rev}^{{commit}}",
    )
    if done is None:
        return None, None, NOT_ONE_COMMIT.format(rev=rev, why=why)
    if done.returncode:
        return None, None, NOT_ONE_COMMIT.format(rev=rev, why=said(done))
    # git takes the first of two refs of one name and says so on stderr.
    if "is ambiguous" in (done.stderr or ""):
        return None, None, AMBIGUOUS.format(rev=rev)
    commit = done.stdout.strip()
    done, why = asked(top, "merge-base", "--is-ancestor", commit, "HEAD")
    if done is None or done.returncode not in (0, 1):
        return None, None, why or said(done)
    if done.returncode:
        return None, None, NOT_DESCENDED.format(rev=rev)
    done, why = asked(top, "rev-parse", f"--short={SHORT}", commit)
    if done is None or done.returncode:
        return None, None, why or said(done)
    return commit, done.stdout.strip(), ""


def rows_of(text, number):
    """`(refusals, line, column, cell)`: where phase NUMBER's Status cell
    stands in TEXT, as the index of its line, the index of the column and the
    cell's value; or why it stands nowhere."""
    header = RUN_PATH._phase_header(text)
    rows, why = RUN_PATH._section_table(text, RUN_PATH.PLAN_PHASES, header)
    if why:
        return [f"{optin.PLAN}: {why}"], None, None, None
    held = [
        (line, cells)
        for line, cells in rows
        if RUN_PATH.NUMBER.fullmatch(cells[0]) and int(cells[0]) == number
    ]
    if len(held) != 1:
        return (
            [NOT_HELD_ONCE.format(plan=optin.PLAN, number=number, times=len(held))],
            None,
            None,
            None,
        )
    reader = RUN_PATH.READER
    start = reader.sections(reader.readable(text), RUN_PATH.PLAN_PHASES)[0]
    line, cells = held[0]
    column = header.index(RUN_PATH.STATUS_CELL)
    # The reader numbers a row from 1 at the line under the heading.
    return [], start + line, column, cells[column]


def rewritten(line, column, value):
    """LINE, one row of a table with its line end, with the cell at COLUMN
    holding VALUE and every other byte as it was."""
    body = line.rstrip("\r\n")
    opening = TABLES.TABLE_ROW.match(body)
    pieces = TABLES.CELL_PIPE.finditer(body, opening.end())
    for _ in range(column):
        next(pieces)
    piece = next(pieces)
    # A row may leave its closing pipe off.
    cell = f" {value} " if piece.group(2) else f" {value}"
    return body[: piece.start(1)] + cell + body[piece.end(1) :] + line[len(body) :]


def parser():
    """The argument parser."""
    parser = argparse.ArgumentParser(
        prog="agentic status-cell",
        description="Write the Status cell of one phase's row of a work item's "
        "frame/plan.md, from a commit or from the issue the phase is deferred "
        "to. Refuses, and writes nothing, where the `## Phases` table is one "
        "its reader refuses, the table does not hold the phase once, or the "
        "value does not resolve.",
    )
    parser.add_argument("item", help="the work item's directory")
    parser.add_argument(
        "--phase", metavar="N", required=True, help="the phase's number"
    )
    value = parser.add_mutually_exclusive_group(required=True)
    value.add_argument(
        "--commit", metavar="REV", help="the commit that closed the phase"
    )
    value.add_argument(
        "--deferred", metavar="ISSUE", help="the issue the phase is handed to"
    )
    return parser


def main(argv=None):
    """The command. Returns the exit code."""
    args = parser().parse_args(sys.argv[1:] if argv is None else list(argv))
    if not os.path.isdir(args.item):
        print(NOT_A_DIRECTORY.format(path=args.item), file=sys.stderr)
        return 2
    plan = os.path.join(args.item, optin.PLAN)
    text, why = OPEN_ROW._read(plan)
    if why:
        print(CANNOT_READ.format(path=plan, why=why), file=sys.stderr)
        return 2

    refusals, line, column, old = [], None, None, None
    number = RUN_PATH.NUMBER.fullmatch(args.phase)
    if not number:
        refusals.append(NOT_A_PHASE.format(phase=args.phase))
    elif text is None:
        refusals.append(NO_PLAN.format(plan=optin.PLAN))
    else:
        refusals, line, column, old = rows_of(text, int(args.phase))

    value, commit, top = None, None, None
    if args.deferred is not None:
        if RUN_PATH.NUMBER.fullmatch(args.deferred):
            value = f"deferred #{args.deferred}"
        else:
            refusals.append(NOT_AN_ISSUE.format(issue=args.deferred))
    else:
        top, why = OPEN_ROW.top_of(args.item, os.getcwd())
        if top is None:
            refusals.append(NO_TOP.format(why=why))
        else:
            commit, value, why = resolved(top, args.commit)
            if commit is None:
                refusals.append(why)

    if refusals:
        for why in refusals:
            print(SAYS.format(why=why), file=sys.stderr)
        return 1

    number = int(args.phase)
    same = old == value or (
        commit is not None
        and RUN_PATH.COMMIT_CELL.fullmatch(old) is not None
        and commit.startswith(old)
    )
    if same:
        print(HELD.format(number=number, value=old))
        return 0
    lines = BLOCKS.gfm_lines(text, keepends=True)
    lines[line] = rewritten(lines[line], column, value)
    try:
        OPEN_ROW._replace(plan, "".join(lines))
    except OSError as exc:
        print(CANNOT_WRITE.format(path=plan, why=exc), file=sys.stderr)
        return 2
    wrote = WROTE.format(number=number, value=value)
    print(REPLACED.format(wrote=wrote, old=old) if old else wrote)
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
