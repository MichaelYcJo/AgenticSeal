"""The reader of the `Who must answer` cell of an open row of a closing memo.

`skills/implement/SKILL.md` *4. The closing memo holds only what the diff
cannot show* gives the cell of an open row of `gaps.md` `## Not verified`
four openings, one for each kind of row: `OPENINGS`, each spelt as that
section spells it. `read` answers one question of a cell: which opening it
holds, with its coordinate, or None where it holds none. The records arm,
`skills/verify/scripts/gate_records.py`, refuses a cell `read` answers None
for, and resolves each coordinate against the work item's records and the
tree; `UNSPELT` is the sentence it refuses such a cell with.

**A cell holds an opening** where, after the blanks at its ends are dropped,
it is the opening, with its coordinate filled in, and either ends there or
goes on with a colon. What follows the colon is the writer's own words,
which nothing here reads. An opening is matched exactly: in lower case, with
single spaces, and with a coordinate of its own shape, so `The broad run`,
`the broad run, by the orchestrator` and `a later act, phase 2.` hold none,
and neither does a cell that opens `a person`, since a person's item
stands in `frame/questions.md` alone. The second cell of a closed row takes the
openings `lib/closed_row.py` reads, and no caller hands one here.

Standard library only, and Python 3.9 syntax, as every module under `lib/`.
"""

import collections
import re

# The four openings, as `skills/implement/SKILL.md` *4. The closing memo
# holds only what the diff cannot show* spells them, each hole in angle
# brackets standing for the coordinate the opening carries.
LATER_ACT = "a later act, phase <N>"
BROAD_RUN = "the broad run"
CHECKS = "the pull request checks, `<path>`"
BEFORE = "before the preflight"
OPENINGS = (LATER_ACT, BROAD_RUN, CHECKS, BEFORE)

# What each hole matches: `<N>` decimal digits, and `<path>` the text between
# the backticks, which holds none.
HOLES = {"<N>": r"([0-9]+)", "<path>": r"([^`]+)"}

SECTION = (
    "`skills/implement/SKILL.md` *4. The closing memo holds only what the "
    "diff cannot show*"
)
UNSPELT = (
    "the `Who must answer` cell of this open row opens with none of the "
    f"openings {SECTION} gives: `{LATER_ACT}`, `{BROAD_RUN}`, "
    f"`` {CHECKS} `` and `{BEFORE}`, each alone or followed by a colon and "
    "the writer's own words"
)

Answerer = collections.namedtuple("Answerer", "opening coordinate")
Answerer.__doc__ = """What `read` gives of a cell: OPENING, the member of
`OPENINGS` the cell opens with, and COORDINATE, the text its hole holds, or
None for an opening with no hole."""


def _pattern(opening):
    """The pattern of OPENING: its words matched exactly, each hole of
    `HOLES` matched as a group, then the cell's end or a colon."""
    pattern = re.escape(opening)
    for hole, group in HOLES.items():
        pattern = pattern.replace(re.escape(hole), group)
    return re.compile(pattern + r"(?::.*)?")


PATTERNS = tuple((opening, _pattern(opening)) for opening in OPENINGS)


def read(cell):
    """The `Answerer` of CELL, the second cell of an open row, or None where
    it opens with none of `OPENINGS`."""
    text = cell.strip()
    for opening, pattern in PATTERNS:
        found = pattern.fullmatch(text)
        if found:
            return Answerer(opening, found.group(1) if found.groups() else None)
    return None
