"""Which rows of a work item's records the pull request body quotes, and the
lines it quotes them in.

`agentic pr-body` (`skills/code-review/scripts/pr_body.py`) composes the
quotes' section of the body from these lines, in the write form, under
`--check`, under `--records` and for the pull request's check, so a row the
body quotes is read once and no hand copy of it stands in `pr.md`.

**The prefix row** is the row of the table under `## Judgments of the run`
of `frame/plan.md` whose `Judgment` cell, with blanks at its start dropped,
opens with `PREFIX_OPEN`, the spelling `templates/records/sdd-plan.md`
gives. A plan holds exactly one. Its `Judgment` cell and then its `Grounds`
cell are quoted, each with the coordinate `PLAN_COORDINATE`. The row is
refused where the plan is not there, holds no such section, holds a table
`lib/tables.py` refuses, holds no row in that spelling or a second one, and
where the row's `Grounds` cell is empty. Which row meant the prefix is
no script's to read, so a row spelt otherwise is not named as a misspelt one.

**A row of `frame/questions.md` is quoted** where its `Who can answer` cell,
trimmed, is exactly `PERSON`: its `Question` cell, and then its `Default
until answered` cell where its `Status` cell, trimmed, reads
`lib/questions.py#OPEN`, and its `Status` cell otherwise, each with the
coordinate `QUESTIONS` and the row's `#` cell. A row whose cell is
exactly `MEASUREMENT` or `WORK` is not quoted. Any other cell, an empty one
among them, is named as not read and nothing of its row is quoted: whether
such a cell meant a person is the judgment of the party that reads the note,
and no refusal stands on it. A table `lib/questions.py` refuses quotes no
row, and a header holding no `Who can answer` or no `Default until answered`
cell is named and quotes none, since a record written under an earlier
release has no such cell.

**A quoted cell is refused**, at the row's line, where it is empty, where
`lib/closing.py` reads a closing keyword or a `details` tag in it, and where
it holds a `<!--` that no `-->` closes, since a `-->` in the next quoted
line would hide everything between.

A line is `- "<cell>" (<coordinate>)`, the cell as `lib/tables.py` reads it
with its ends trimmed.

Standard library only, and Python 3.9 syntax: `pr_body.py` loads it on
whatever `python3` starts it.
"""

import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks
import closing
import lines
import optin
import questions
import tables

HEADING = "## Judgments of the run"
JUDGMENTS_HEADER = ("Date", "Judgment", "Grounds", "Judged against")
JUDGMENT_CELL = "Judgment"
GROUNDS_CELL = "Grounds"
PREFIX_OPEN = "Which prefix the pull request's title takes:"
PLAN = optin.PLAN
QUESTIONS = optin.QUESTIONS
PLAN_COORDINATE = f"`{PLAN}` *Judgments of the run*"
WHO_CELL = questions.WHO_CELL
DEFAULT_CELL = questions.DEFAULT_CELL
QUESTION_CELL = questions.QUESTION_CELL
PERSON = "a person"
MEASUREMENT = "a measurement"
WORK = "the work"

NO_PLAN = (
    "is not there, so the body has no prefix row to quote; the orchestrator "
    f"writes a row whose `{JUDGMENT_CELL}` cell opens with `{PREFIX_OPEN}`"
)
SPELLING = (
    f"the body quotes the one row whose `{JUDGMENT_CELL}` cell opens with "
    f"`{PREFIX_OPEN}`, as `templates/records/sdd-plan.md` spells it"
)
NO_SECTION = f"holds no `{HEADING}` section, and {SPELLING}"
TWO_SECTIONS = f"holds a second `{HEADING}` section, and {SPELLING}"
NO_ROW = f"holds no row under `{HEADING}` whose `{JUDGMENT_CELL}` cell opens with `{PREFIX_OPEN}`, and {SPELLING}"
SECOND_ROW = (
    f"is a second row whose `{JUDGMENT_CELL}` cell opens with `{PREFIX_OPEN}`; "
    "the body quotes one, so the plan holds one such row"
)
EMPTY_CELL = "holds an empty `{cell}` cell, which the body quotes; write it"
OPENS_COMMENT = (
    "holds a `<!--` that no `-->` closes in its `{cell}` cell, and a `-->` in a "
    "later quoted line would hide the lines between; write it in a code span"
)
HOLDS_TAG = (
    "holds `{tag}` in its `{cell}` cell, a `details` tag GitHub would read as "
    "a fold's end; write it in a code span"
)
HOLDS_KEYWORD = (
    "holds a closing keyword before #{number} in its `{cell}` cell, which "
    "would close that issue when this pull request ships; write #{number} "
    "in a code span"
)
NOT_READ = (
    f"row {{number}} of `{QUESTIONS}` holds {{cell}} in its `{WHO_CELL}` cell, "
    f"which is none of `{PERSON}`, `{MEASUREMENT}` and `{WORK}`, so nothing of "
    "the row is read or quoted"
)
NO_CELL = (
    f"the questions' table of `{QUESTIONS}` holds no `{{cell}}` cell in its "
    "header, so no row is quoted"
)

# One line of the quotes' section: its text, the record it quotes and the
# line of the row in that record, 1-based.
Quote = collections.namedtuple("Quote", "text rel line")


def _quote(cell, coordinate, rel, line):
    return Quote(f'- "{cell.strip()}" ({coordinate})', rel, line)


def _end(shown, start):
    """The index of the line that ends the section opened at START: the
    first heading of its level or shallower, else `len(SHOWN)`."""
    level = lines.heading_level(shown[start]) or 1
    for i in range(start + 1, len(shown)):
        found = lines.heading_level(shown[i])
        if found is not None and found <= level:
            return i
    return len(shown)


def _prefix(plan):
    """`(quotes, causes)` for the prefix row of the plan text PLAN."""
    if plan is None:
        return [], [(PLAN, 0, NO_PLAN)]
    shown = lines.readable(plan)
    starts = lines.sections(shown, HEADING)
    if not starts:
        return [], [(PLAN, 0, NO_SECTION)]
    if len(starts) > 1:
        return [], [(PLAN, starts[1] + 1, TWO_SECTIONS)]
    raw = blocks.gfm_lines(plan)
    rows, refusals = tables.gfm_table(
        "\n".join(raw[starts[0] + 1 : _end(shown, starts[0])]), JUDGMENTS_HEADER
    )
    if refusals:
        return [], [(PLAN, 0, f"{refusals[0]}; {SPELLING}")]
    found = [
        (starts[0] + 1 + number, cells)
        for number, cells in rows
        if cells[1].strip().startswith(PREFIX_OPEN)
    ]
    if not found:
        return [], [(PLAN, 0, NO_ROW)]
    if len(found) > 1:
        return [], [(PLAN, found[1][0], SECOND_ROW)]
    line, cells = found[0]
    out, causes = [], []
    for name, cell in (
        (JUDGMENT_CELL, cells[1]),
        (GROUNDS_CELL, cells[2]),
    ):
        out.append(_quote(cell, PLAN_COORDINATE, PLAN, line))
        causes += _misread(PLAN, line, name, cell)
    return out, causes


def _opens_comment(cell):
    """Whether CELL holds, outside a code span, a `<!--` that no `-->` after
    it closes, as `lib/closing.py#SPAN` reads a span."""
    text = closing.SPAN.sub(" ", cell)
    at = text.find("<!--")
    while at >= 0:
        end = text.find("-->", at + 4)
        if end < 0:
            return True
        at = text.find("<!--", end + 3)
    return False


def _misread(rel, line, name, cell):
    """`(rel, line, why)` for each thing GitHub would read in the quoted
    CELL, the cell NAME of the row at LINE of REL, beside its text, and one
    for the cell's being empty."""
    if not cell.strip():
        return [(rel, line, EMPTY_CELL.format(cell=name))]
    read = closing.misread(cell)
    causes = []
    if _opens_comment(cell):
        causes.append(OPENS_COMMENT.format(cell=name))
    if read.tag:
        causes.append(HOLDS_TAG.format(tag=read.tag, cell=name))
    causes += [HOLDS_KEYWORD.format(number=n, cell=name) for n in read.issues]
    return [(rel, line, why) for why in causes]


def _asked(text):
    """`(quotes, causes, notes)` for the questions' table of the text TEXT."""
    if text is None:
        return [], [], []
    found, why = questions.facts(text)
    if why is not None or not found:
        return [], [], []
    head = questions.header(text)
    missing = [cell for cell in (WHO_CELL, DEFAULT_CELL) if cell not in head]
    if missing:
        return [], [], [NO_CELL.format(cell=cell) for cell in missing]
    out, causes, notes = [], [], []
    for fact in found:
        who = fact.who.strip()
        if who in (MEASUREMENT, WORK):
            continue
        if who != PERSON:
            cell = f"`{who}`" if who else "an empty cell"
            notes.append(NOT_READ.format(number=fact.number, cell=cell))
            continue
        coordinate = f"`{QUESTIONS}` {fact.number}"
        open_row = fact.status.strip() == questions.OPEN
        for name, cell in (
            (QUESTION_CELL, fact.question),
            (
                DEFAULT_CELL if open_row else questions.STATUS_CELL,
                fact.default if open_row else fact.status,
            ),
        ):
            out.append(_quote(cell, coordinate, QUESTIONS, fact.line))
            causes += _misread(QUESTIONS, fact.line, name, cell)
    return out, causes, notes


def quotes(plan, asked):
    """`(quoted, causes, notes)` for the plan text PLAN and the questions'
    text ASKED, each None where the file is not there: QUOTED, a `Quote`
    for each line of the quotes' section, the prefix row's first and then
    each row a person answers, in the table's order; CAUSES, `(path, line,
    why)` for each refusal, LINE 0 where the cause is the whole file; and
    NOTES, one sentence for each thing named as not read, which changes no
    exit code."""
    first, causes = _prefix(plan)
    second, more, notes = _asked(asked)
    return first + second, causes + more, notes
