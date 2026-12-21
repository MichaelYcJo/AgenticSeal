"""The reader of the `closure:` value of a closed row of a closing memo.

`skills/implement/SKILL.md` *The second cell of a closed row names exactly
what closed the item* gives the `closure:` line of a closed row block of
`gaps.md` two openings, one for each thing that can close an item:
`OPENINGS`, each spelt as that paragraph spells it. `RAN` says a run closed
it, and names the command as it ran and the commit of the work item's
branch whose tree it read. `RECORDED` says a record of the work item holds
what closed it, and names the record's path from the work item's directory.
`read` answers one question of a value: which opening it holds, with its
coordinates, or None where it holds neither. `ran` composes the opening
`RAN` from a command and a commit, `recorded` the opening `RECORDED` from a
path, and `spelt` the opening a `Closing` reads, so the party that writes a value, `agentic close-row`
(`skills/implement/scripts/close_row.py`) among them, and the records arm,
`skills/verify/scripts/gate_records.py`, which reads it, share one
spelling. The arm refuses a value `read` answers None for with `UNSPELT`,
and resolves each coordinate against git and the work item's directory.

**A value holds an opening** where, after the blanks at its ends are dropped,
it is the opening, with its coordinates filled in, and either ends there or
goes on with a colon. What follows the colon is the writer's own words,
which nothing here reads. An opening is matched exactly: in lower case, with
single spaces, with the command and the path each between single backticks
and holding none, and with a commit of 7 to 40 hexadecimal digits in lower
case between single backticks. A row the settling session closes takes no
opening, and no caller hands its value here.

The module is named for the row and not `closing`, since `lib/closing.py`
reads the closing keywords of a pull request body. It reads no file and
calls no git. Standard library only, and Python 3.9 syntax, as every module
under `lib/`.
"""

import collections
import re

# The two openings, as `skills/implement/SKILL.md` *The second cell of a
# closed row names exactly what closed the item* spells them, each hole in
# angle brackets standing for the coordinate the opening carries.
RAN = "ran `<command>` at `<commit>`"
RECORDED = "recorded in `<path>`"
OPENINGS = (RAN, RECORDED)

# What each hole matches: `<command>` and `<path>` the text between the
# backticks, which holds no backtick and no line break, and `<commit>` 7 to
# 40 hexadecimal digits in lower case.
HOLES = {
    "<command>": r"([^`\r\n]+)",
    "<commit>": r"([0-9a-f]{7,40})",
    "<path>": r"([^`\r\n]+)",
}
COMMIT = re.compile(HOLES["<commit>"])

SECTION = (
    "`skills/implement/SKILL.md` *The second cell of a closed row names "
    "exactly what closed the item*"
)
UNSPELT = (
    "the `closure:` line of this closed row opens with neither of the openings "
    f"{SECTION} gives: `` {RAN} `` and `` {RECORDED} ``, each alone or "
    "followed by a colon and the writer's own words"
)

Closing = collections.namedtuple("Closing", "opening command commit path")
Closing.__doc__ = """What `read` gives of a value: OPENING, the member of
`OPENINGS` the value opens with; COMMAND and COMMIT, the text of the holes of
`RAN`, or None; and PATH, the text of the hole of `RECORDED`, or None."""


def _pattern(opening):
    """The pattern of OPENING: its words matched exactly, each hole of
    `HOLES` matched as a group, then the value's end or a colon."""
    pattern = re.escape(opening)
    for hole, group in HOLES.items():
        pattern = pattern.replace(re.escape(hole), group)
    return re.compile(pattern + r"(?::.*)?")


PATTERNS = ((RAN, _pattern(RAN)), (RECORDED, _pattern(RECORDED)))


def read(value):
    """The `Closing` of VALUE, the `closure:` value of a closed row, or None
    where it opens with neither of `OPENINGS`."""
    text = value.strip()
    for opening, pattern in PATTERNS:
        found = pattern.fullmatch(text)
        if not found:
            continue
        if opening == RAN:
            return Closing(RAN, found.group(1), found.group(2), None)
        return Closing(RECORDED, None, None, found.group(1))
    return None


def spelt(found):
    """The opening of FOUND, a `Closing`, with its coordinates filled in."""
    if found.opening == RAN:
        return ran(found.command, found.commit)
    return RECORDED.replace("<path>", found.path)


def ran(command, commit):
    """The opening `RAN` naming COMMAND as it ran and COMMIT, which `read`
    reads back as both. ValueError where COMMAND is empty or holds a
    backtick or a line break, or COMMIT is not 7 to 40 hexadecimal digits in
    lower case: a value cannot hold either."""
    if not command or "`" in command or "\n" in command or "\r" in command:
        raise ValueError(f"a block cannot hold the command {command!r}")
    if not COMMIT.fullmatch(commit):
        raise ValueError(f"a block cannot hold the commit {commit!r}")
    return RAN.replace("<command>", command).replace("<commit>", commit)


def recorded(path):
    """The opening `RECORDED` naming PATH, which `read` reads back as it.
    ValueError where PATH is empty or holds a backtick or a line break: a
    value cannot hold it."""
    if not path or "`" in path or "\n" in path or "\r" in path:
        raise ValueError(f"a block cannot hold the path {path!r}")
    return RECORDED.replace("<path>", path)
