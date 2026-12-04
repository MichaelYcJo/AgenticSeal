"""Whether a line is live is asked by what the line does (#872).

Four readers decide whether a record line is live, and they give three
answers, because they read three kinds of line:
`docs/checks/the-fold.md` *The fold, and what tells it from a deletion*
states the rule. This module is the
one place the four stand side by side. Each per-reader module owns that
reader's edges; this one pins only the answer each reader's docstring, or the
statement, already gives on a small corpus of shapes, so a reader whose answer
moves on one shape is a red cell naming the reader and the shape.

A cell no docstring answers in so many words is answered by the reader's
stated bias, and `BY_BIAS` names each such cell rather than leaving it to look
like a quotation. The table pins stated directions and discovers no edges: a
shape nobody stated an answer for is not in it.
"""

import importlib.util
import os
import re
import sys

import pytest
from conftest import ROOT, load_lib_module, section

# No TARGET: its cases hold whether a line is live across the four readers of a record line and docs/checks/the-fold.md.


STATEMENT_DOC = os.path.join(ROOT, "docs", "checks", "the-fold.md")
OPENING = "**Whether a line is live is asked by what the line does"


def _load(name, relative):
    """A script by path, registered under NAME first, the way the per-reader
    modules load the same files."""
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, relative))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


checker = _load("agentic_checker_for_liveness", "skills/verify/scripts/coordinates.py")
reader = _load("agentic_reader_for_liveness", "lib/lines.py")
tables = load_lib_module("tables.py", "agentic_tables_for_liveness")

WORK_ITEM = "1700000001-alpha"
# One ledger row, spelled as a table row so every reader reads the same line.
ROW = (
    f'| a claim | `agentory/threads/{WORK_ITEM}/frame/design.md#"# alpha"@abcdef12` '
    "| read | 2026-01-01 | |"
)

# --- the corpus --------------------------------------------------------------

SHAPES = {
    "a fence that closes": ["intro", "", "```", ROW, "```", "", "after"],
    "a fence nobody closed": ["intro", "", "```", ROW, "", "after"],
    "a comment that closes": ["intro", "", "<!--", ROW, "-->", "", "after"],
    "a comment nobody closed": ["intro", "", "<!--", ROW, "", "after"],
    "a mid-line comment before the row": [
        "intro",
        "",
        "text <!-- aside --> " + ROW,
        "",
        "after",
    ],
    "a plain line": ["intro", "", ROW, "", "after"],
    # The one shape markdown will not answer without a block model: the
    # backtick on the first line is literal if the paragraph ends first, and a
    # code span reaching the third line if it does not. Under the first
    # reading the row is inside a comment; under the second it is not.
    "a lone backtick leaves the comment in doubt": [
        "intro with a ` lone run",
        "<!--",
        "the partner ` here",
        ROW,
        "-->",
        "",
        "after",
    ],
    # A fence opened at two spaces: the shared delimiter rule closes it, and
    # `lib/blocks.py#walk` is not sure of it, because a list item's end can
    # end a construct indented that way. It is the first of three shapes here
    # on which the shared delimiter rule and the walk part.
    "a fence the walk is not sure of": [
        "intro",
        "",
        "  ```",
        ROW,
        "  ```",
        "",
        "after",
    ],
    # The second: a fence that closes inside a line-start comment that closes
    # is comment text to a renderer, so the walk opens no fence there, while
    # the shared delimiter rule does.
    "a fence inside a comment that closes": [
        "intro",
        "",
        "<!--",
        "```",
        ROW,
        "```",
        "-->",
        "",
        "after",
    ],
    # The third: a fence that closes below a fence nobody closed. The
    # delimiter rule never closes the outer `~~~~`, so it reads everything
    # below it; the walk reads that opener as an ordinary line and takes the
    # inner fence as certain, which a renderer hides either way.
    "a closed fence below a fence nobody closed": [
        "intro",
        "",
        "~~~~",
        "x",
        "```",
        ROW,
        "```",
        "",
        "after",
    ],
}

ORDER = list(SHAPES)


def row_index(lines):
    return next(i for i, line in enumerate(lines) if ROW in line)


def as_text(lines):
    return "\n".join(lines) + "\n"


# --- one adapter per reader: is the row's line READ? ------------------------


def checker_quoted_lines(lines, tmp_path):
    """Read where the index is absent from the set `unquoted` blanks."""
    return row_index(lines) not in checker.quoted_lines(lines)


def lines_live_lines(lines, tmp_path):
    """Read where the flag beside the row's line is True."""
    return list(reader.live_lines(lines))[row_index(lines)][1]


def tables_hidden_lines(lines, tmp_path):
    """Read where the index is absent from the map of hidden lines."""
    hidden, _opened = tables.hidden_lines(lines)
    return row_index(lines) not in hidden


def lines_readable(lines, tmp_path):
    """Read where the row's line comes back non-blank."""
    return bool(reader.readable(as_text(lines))[row_index(lines)].strip())


# --- the table ---------------------------------------------------------------

HOLDS, EXCUSES, COUNTS = "holds", "excuses or declares", "counts"
R, N = "read", "not read"

# reader: (its adapter, the answer it gives, how the statement spells it,
#          and its answer on each shape in ORDER)
TABLE = {
    "coordinates.py#quoted_lines": (
        checker_quoted_lines,
        HOLDS,
        "kernel's `quoted_lines`",
        (N, R, R, R, R, R, R, N, N, R),
    ),
    "lines.py#live_lines": (
        lines_live_lines,
        EXCUSES,
        # The name alone, as for `hidden_lines` below: the statement spells
        # the module the reader stood in before #1482 moved it to
        # `lib/lines.py`, and `docs/` is written at the settle.
        "#live_lines`",
        (N, N, N, N, R, R, N, N, N, N),
    ),
    "tables.py#hidden_lines": (
        tables_hidden_lines,
        EXCUSES,
        # The name alone: the statement spells the module the reader stood
        # in before #1454 moved it to `lib/tables.py`, and `docs/` is
        # written at the settle.
        "#hidden_lines`",
        (N, N, N, R, R, R, N, N, N, N),
    ),
    "lines.py#readable": (
        lines_readable,
        COUNTS,
        "#readable`",
        (N, N, R, R, R, R, R, N, N, N),
    ),
}

# The cells answered by the reader's stated bias rather than by a sentence of
# its docstring naming the shape.
BY_BIAS = {
    # "a line begins live when it begins outside a fenced block, outside an
    # HTML comment" -- a region nobody closed runs to the end of the file, and
    # a line inside it begins inside it.
    ("lines.py#live_lines", "a fence nobody closed"),
    ("lines.py#live_lines", "a comment nobody closed"),
    # `hidden_lines` on a mid-line comment is not here: the comment closes on
    # the row's own line, the walk is sure of it, and the docstring states
    # the answer -- a line is hidden only "inside a fenced block or a
    # line-start HTML comment block that closes" (round 1's note 4).
}

CELLS = [
    pytest.param(name, shape, id=f"{name} on {shape}")
    for name in TABLE
    for shape in ORDER
]


@pytest.mark.parametrize("name, shape", CELLS)
def test_each_reader_gives_its_stated_answer_on_each_shape(name, shape, tmp_path):
    """S4. One cell per reader and shape: the reader, asked through its
    adapter whether the row's line is read, gives the answer the table states.
    The id names the reader and the shape, so a direction that moves is read
    off the failure line."""
    adapter, _answer, _spelling, answers = TABLE[name]
    want = answers[ORDER.index(shape)]
    got = R if adapter(SHAPES[shape], tmp_path) else N
    assert got == want, (
        f"{name} gives {got!r} on {shape!r}; the table states {want!r}"
        + (" (by its stated bias)" if (name, shape) in BY_BIAS else "")
    )


def test_every_row_answers_every_shape_and_names_a_stated_cell():
    """The table is square, and every `BY_BIAS` label names a cell in it."""
    for name, (_adapter, answer, _spelling, answers) in TABLE.items():
        assert len(answers) == len(ORDER), name
        assert answer in (HOLDS, EXCUSES, COUNTS), name
    for name, shape in BY_BIAS:
        assert name in TABLE and shape in SHAPES, (name, shape)


def statement():
    """The statement from its bold opening, within *The fold, and what tells it
    from a deletion*, to the next statement's or the end of the section."""
    with open(STATEMENT_DOC, encoding="utf-8") as handle:
        lines = section(
            handle.read(), "## The fold, and what tells it from a deletion"
        ).split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith(OPENING))
    body = [lines[start]]
    for line in lines[start + 1 :]:
        if line.startswith("**"):
            break
        body.append(line)
    return "\n".join(body)


def bullets(text):
    """{answer: the bullet that states it}, keyed by the capitalised word the
    bullet opens on."""
    keys = {"HOLDS": HOLDS, "EXCUSES": EXCUSES, "COUNTED": COUNTS}
    found = {}
    for chunk in re.split(r"\n(?=- \*\*)", text):
        for word, answer in keys.items():
            if chunk.startswith("- **") and word in chunk.split("**")[1]:
                found[answer] = " ".join(chunk.split())
    return found


def test_the_statement_names_each_reader_under_its_answer():
    """S1. The statement in `docs/` and this table say the same thing: every
    reader is named in the bullet of the answer the table gives it, and in no
    other bullet."""
    found = bullets(statement())
    # The three answers, each the bold word a bullet of the statement opens
    # on, which a reader of `docs/` looks a reader's answer up by.
    assert set(found) == {HOLDS, EXCUSES, COUNTS}, sorted(found)
    for name, (_adapter, answer, spelling, _answers) in TABLE.items():
        # The reader's name as the statement cites it, which a reader of
        # `docs/` resolves to the function.
        assert spelling in found[answer], (name, answer)
        for other, text in found.items():
            if other != answer:
                # `docs/checks/the-fold.md` *Whether a line is live is asked
                # by what the line does*: the four readers give three
                # answers, each reader one, so its name stands in no other
                # answer's bullet.
                assert spelling not in text, (name, other)
