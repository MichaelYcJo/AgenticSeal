"""The one reader of a work item's `frame/questions.md` table.

`agentic path` (`skills/code-review/scripts/run_path.py`) draws a question
for each row of the questions' table, in the file on disk and in the file as
each commit holds it, and `agentic pr-body`
(`skills/code-review/scripts/pr_body.py`) writes the body's *Questions*
section with its two fixed lines, which the pull request's body arm composes
again. Both read the file here, so the drawing and the body agree on which
lines are a table and which table holds no row (#1844).

**A table line** is a line `lib/tables.py` shows, outside every fenced
block and every HTML comment block that closes, and reads cells from as a
table's row (`tables.table_cells`). So a line indented up to three spaces
can be one, and a line holding nothing after its leading pipe, or a pipe
after an even run of backslashes, is none, as cmark-gfm renders them.

**A table holds no row** where a table line with no table line directly
above it is a header over a delimiter row of the header's width directly
below it, as `tables.opens_table` reads a table's opening, and no table line
stands directly below that delimiter row. A table line directly above it
makes the line a row of the table above, so the delimiter row of a table
whose first row is written in dashes opens no table of its own.

**The questions' table** is the first table, among the lines
`lib/tables.py` shows, whose header's first cell is `#` and that holds a
`Question` and a `Status` cell, and `HEADER`, the template's, where none
does, so the table is refused in that header's name. Its rows are read by
`tables.gfm_table`. A file that holds no table line holds no question and no
refusal, as a frame that leaves none open is written.

**A row's facts** (`facts`) are what a script reads of a row beyond its
three cells: its `Summary` cell, the name of the option its `Status` cell
names, and which of the two the row lacks. It gives the row's `Who can answer`
and `Default until answered` cells too, which `lib/body_quotes.py` reads for
the rows the body quotes. An option's name is the text of
a `**` span of the row's `Options & what each implies` cell. The row's
chosen option is the first `**` span of its `Status` cell whose text is the
text of such a span, compared exactly, and a `Status` that reads `open`
names none and lacks none. A header with no `Summary` cell gives every row
no summary.

Standard library only, and Python 3.9 syntax: `run_path.py` and
`pr_body.py` load it on whatever `python3` starts them.
"""

import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks
import tables

# The questions' table's header as `templates/records/sdd-questions.md`
# gives it, and the three cells a header of another release is read by
# where its other cells are spelt otherwise.
HEADER = (
    "#",
    "Summary",
    "Question",
    "Who can answer",
    "Options & what each implies",
    "Default until answered",
    "Status",
)
NUMBER_CELL = "#"
SUMMARY_CELL = "Summary"
QUESTION_CELL = "Question"
OPTIONS_CELL = "Options & what each implies"
WHO_CELL = "Who can answer"
DEFAULT_CELL = "Default until answered"
STATUS_CELL = "Status"
OPEN = "open"
LACKS_SUMMARY = "summary"
LACKS_OPTION = "option"


def _shown(text):
    """`[(index, line)]` for each line of TEXT `lib/tables.py` shows, its
    index into `blocks.gfm_lines(TEXT)`."""
    return list(tables.unfenced(blocks.gfm_lines(text)))


def table_lines(text):
    """The index into `blocks.gfm_lines(TEXT)` of each table line of TEXT,
    in order."""
    return [i for i, line in _shown(text) if tables.table_cells(line)]


def rowless(text):
    """The index into `blocks.gfm_lines(TEXT)` of the header of each table
    of TEXT that holds no row."""
    shown = _shown(text)
    held = set(table_lines(text))
    return {
        i
        for k, (i, line) in enumerate(shown)
        if i - 1 not in held
        and tables.opens_table(i, line, shown[k + 1 : k + 2])
        and i + 2 not in held
    }


def header(text):
    """The header of the questions' table of TEXT, as its cells: the first
    table line `lib/tables.py` shows whose first cell is `NUMBER_CELL` and
    that holds a `QUESTION_CELL` and a `STATUS_CELL`; `HEADER` where none
    does."""
    for _i, line in _shown(text):
        cells = tables.table_cells(line)
        if (
            cells
            and cells[0] == NUMBER_CELL
            and QUESTION_CELL in cells
            and STATUS_CELL in cells
        ):
            return cells
    return HEADER


def rows(text):
    """`(rows, why)`: `(number, question, status)` for each row of the
    questions' table of TEXT, in its order, and WHY None; or no row and WHY
    the walker's sentence where `tables.gfm_table` refuses the table. A
    TEXT that holds no table line gives no row and no WHY."""
    if not table_lines(text):
        return [], None
    head = header(text)
    found, refusals = tables.gfm_table(text, head)
    if refusals:
        return [], refusals[0]
    question, status = head.index(QUESTION_CELL), head.index(STATUS_CELL)
    return [(cells[0], cells[question], cells[status]) for _line, cells in found], None


Fact = collections.namedtuple(
    "Fact", "number summary option status line lacks question who default"
)
Fact.__doc__ = """One row of the questions' table, as `facts` gives it: NUMBER, its `#`
cell; SUMMARY, its `Summary` cell or None where the header holds none or the
cell is empty; OPTION, the name of the option its STATUS names or None;
STATUS, its `Status` cell; LINE, the row's 1-based line in the file; LACKS,
the tuple of `LACKS_SUMMARY` and `LACKS_OPTION` the row lacks, in that order;
and QUESTION, WHO and DEFAULT, its `Question`, `Who can answer` and `Default
until answered` cells as they stand, the last two None where the header holds
no such cell."""

_BOLD = re.compile(r"\*\*(.+?)\*\*")


def bold(cell):
    """The text of each `**` span of CELL, in order."""
    return _BOLD.findall(cell)


def facts(text):
    """`(facts, why)`: a `Fact` for each row of the questions' table of TEXT,
    in its order, and WHY None; or no fact and WHY the walker's sentence where
    `tables.gfm_table` refuses the table. A TEXT that holds no table line
    gives no fact and no WHY, as `rows` does."""
    if not table_lines(text):
        return [], None
    head = header(text)
    found, refusals = tables.gfm_table(text, head)
    if refusals:
        return [], refusals[0]
    at = {name: head.index(name) for name in head}
    out = []
    for line, cells in found:
        summary = cells[at[SUMMARY_CELL]].strip() if SUMMARY_CELL in at else ""
        status = cells[at[STATUS_CELL]]
        names = bold(cells[at[OPTIONS_CELL]]) if OPTIONS_CELL in at else []
        option = next((n for n in bold(status) if n in names), None)
        lacks = []
        if not summary:
            lacks.append(LACKS_SUMMARY)
        if status.strip() != OPEN and option is None:
            lacks.append(LACKS_OPTION)
        question = cells[at[QUESTION_CELL]]
        who = cells[at[WHO_CELL]] if WHO_CELL in at else None
        default = cells[at[DEFAULT_CELL]] if DEFAULT_CELL in at else None
        out.append(
            Fact(
                cells[0],
                summary or None,
                option,
                status,
                line,
                tuple(lacks),
                question,
                who,
                default,
            )
        )
    return out, None
