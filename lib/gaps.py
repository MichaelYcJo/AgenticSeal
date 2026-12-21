"""Shared reader: the rows of a closing memo, `gaps.md`.

`verify` condition 4 lets a claim go out unproven as long as the row names
who answers it, and this module reads those rows: `check_text` reads one
memo's text into a `Memo`, `check_file` reads one memo on disk, and
`open_record_rows` lists what is open in a work item's memo.
`skills/verify/scripts/unverified_check.py`, the `agentic unverified` command,
reports them over a tree, `skills/settle/scripts/settle.py` refuses to take a
directory that still holds one, `skills/verify/scripts/gate_records.py` reads
them at the gate, and `agentic open-row` and `agentic close-row` write them.

**A row is one `aicd` block** of `lib/fields.py#MEMO_BLOCK`, its keys in the
order `unverified:`, `item:`, `answerer:`, `state:`, then `closure:` exactly
where the state is `closed`. A memo with nothing unverified holds the one
block `unverified: none`, then `grounds:`, and no other key. A row is closed
by changing its `state:` and adding its `closure:`, never by deleting the
block. A block is read wherever it stands in the memo: no heading and no line
of prose decides a row.

**A memo reads as one of five readings**, the first that holds:

  old form  a line of the memo, its trailing white space apart, is the head of
            the table the blocks replaced (`HEAD`)
  unread    a block the form refuses, a line `lib/fields.py#read` refuses, a
            key out of order or missing, an id two blocks hold, or an
            `unverified: none` block beside a row or a second one
  no block  the memo holds no block of the form
  rows      it holds row blocks
  none      it holds the `unverified: none` block alone

The last two alone are a count of the rows. `errors` names why the others are
not, and a reader acts on a memo of those three as on one it cannot count:
never as one with nothing open. A fence like a block is named in `notices` and
decides no reading.

The lines are `lib/blocks.py`'s, the block grammar `lib/fields.py`'s and the
memo's file name `lib/optin.py#GAPS`, each imported beside it. Standard
library only, and Python 3.9 syntax, as every module under `lib/`.
"""

import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks
import fields
from gitcmd import under_root
from optin import GAPS

# The section whose text `agentic pr-body` copies, and where a command that
# begins a memo writes its row.
HEADING = "## Not verified"
# The head of the table a memo held before its rows were blocks.
HEAD = "| Item | Who must answer |"

OLD_FORM = "old form"
UNREAD = "unread"
NO_BLOCK = "no block"
ROWS = "rows"
NONE = "none"

FORM = (
    "`skills/implement/SKILL.md` *4. The closing memo holds only what the "
    "diff cannot show*"
)
SAID_OLD_FORM = (
    f"`{HEAD}` is the head of the table a memo held before its rows were "
    f"blocks, which nothing reads: rewrite each row as a block, as {FORM} gives"
)
SAID_NO_BLOCK = (
    f"the memo holds no row block and no `unverified: {fields.NONE_ID}` block, "
    "so its rows cannot be counted"
)
ORDER = tuple(fields.MEMO_BLOCK.keys)
ROW_KEYS = (fields.ITEM, fields.ANSWERER, fields.STATE)
OUT_OF_ORDER = (
    "`{key}` stands after `{other}`: a memo's block holds its keys in the "
    "order " + ", ".join(f"`{key}`" for key in ORDER)
)
ROW_LACKS = "the row's block holds no `{key}` line, and a row holds one"
NO_CLOSURE = (
    f"a row whose state is `{fields.CLOSED}` holds a `{fields.CLOSURE}` line, "
    "which says what closed it"
)
CLOSURE_OPEN = f"a row whose state is `{fields.OPEN}` holds no `{fields.CLOSURE}` line"
ROW_GROUNDS = (
    f"`{fields.GROUNDS}` belongs to the `unverified: {fields.NONE_ID}` block, "
    "and no row holds it"
)
NONE_NEEDS = f"the `unverified: {fields.NONE_ID}` block holds a `{fields.GROUNDS}` line"
NONE_HOLDS = (
    f"the `unverified: {fields.NONE_ID}` block holds `{fields.GROUNDS}` and no "
    "`{key}`"
)
SAME_ID = "id {id} is held by the block at line {line}: each row has its own"
NONE_BESIDE = (
    f"an `unverified: {fields.NONE_ID}` block stands beside a row block: a memo "
    "with a row says nothing of the kind"
)
NONE_TWICE = f"a second `unverified: {fields.NONE_ID}` block: a memo holds one"

# A row as the reader gives it. `line` is the block's opener, `lines` maps a
# key to the line that holds it, and `closure` is None on an open row.
Row = collections.namedtuple("Row", "line id item answerer state closure lines")
# `blocks` are every block that parsed, a refused one of this module's among
# them; `rows` those that are rows of the form; `errors` and `notices` are
# `(line, why)`.
Memo = collections.namedtuple("Memo", "reading rows errors notices blocks")


def is_open(row):
    return row.state == fields.OPEN


def said(row):
    """What a command prints of an open row: its id, its item and its
    answerer."""
    return f"{row.id}  {row.item}  —  {row.answerer}"


def none_block(block):
    return block.fields[fields.UNVERIFIED].value == fields.NONE_ID


def _refused(block):
    """`(line, why)` where BLOCK, a parsed block, does not hold the keys of its
    form in their order, else None."""
    got = block.fields
    last = None
    for key in sorted(got, key=lambda k: got[k].line):
        if last is not None and ORDER.index(key) < ORDER.index(last):
            return got[key].line, OUT_OF_ORDER.format(key=key, other=last)
        last = key
    if none_block(block):
        for key in (*ROW_KEYS, fields.CLOSURE):
            if key in got:
                return got[key].line, NONE_HOLDS.format(key=key)
        if fields.GROUNDS not in got:
            return block.line, NONE_NEEDS
        return None
    if fields.GROUNDS in got:
        return got[fields.GROUNDS].line, ROW_GROUNDS
    for key in ROW_KEYS:
        if key not in got:
            return block.line, ROW_LACKS.format(key=key)
    closed = got[fields.STATE].value == fields.CLOSED
    if closed and fields.CLOSURE not in got:
        return block.line, NO_CLOSURE
    if not closed and fields.CLOSURE in got:
        return got[fields.CLOSURE].line, CLOSURE_OPEN
    return None


def _row(block):
    got = block.fields
    closure = got.get(fields.CLOSURE)
    return Row(
        block.line,
        int(got[fields.UNVERIFIED].value),
        got[fields.ITEM].value,
        got[fields.ANSWERER].value,
        got[fields.STATE].value,
        closure.value if closure else None,
        {key: field.line for key, field in got.items()},
    )


def check_text(text):
    """The reader of one closing memo's text: a `Memo`, its reading the first
    that holds of the module's five. There is one reading, whoever asks.
    `rows` holds every block that is a row of the form, whatever the memo
    reads as, so a reader can name what it holds of a memo it cannot count."""
    read = fields.read(text, fields.MEMO)
    errors = list(read.refusals)
    rows, seen, row_blocks, nones = [], {}, False, []
    for block in read.blocks:
        ident = block.fields[fields.UNVERIFIED].value
        if ident == fields.NONE_ID:
            nones.append(block)
        else:
            row_blocks = True
            if ident in seen:
                errors.append((block.line, SAME_ID.format(id=ident, line=seen[ident])))
                continue
            seen[ident] = block.line
        refused = _refused(block)
        if refused:
            errors.append(refused)
        elif ident != fields.NONE_ID:
            rows.append(_row(block))
    if nones and row_blocks:
        errors.append((nones[0].line, NONE_BESIDE))
    errors += [(block.line, NONE_TWICE) for block in nones[1:]]
    errors.sort()

    head = next(
        (
            number
            for number, line in enumerate(blocks.gfm_lines(text or ""), 1)
            if line.rstrip() == HEAD
        ),
        None,
    )
    if head is not None:
        reading, errors = OLD_FORM, [(head, SAID_OLD_FORM)]
    elif errors:
        reading = UNREAD
    elif not read.blocks:
        reading, errors = NO_BLOCK, [(1, SAID_NO_BLOCK)]
    else:
        reading = ROWS if row_blocks else NONE
    return Memo(reading, rows, errors, list(read.notices), list(read.blocks))


def check_file(path):
    """`check_text` of the closing memo at PATH; a file that cannot be read is
    `unread` at line 0."""
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError as exc:
        return Memo(UNREAD, [], [(0, f"cannot be read: {exc}")], [], [])
    return check_text(text)


def _memo_of(root, directory):
    """The `Memo` of the work item's `gaps.md` on disk, DIRECTORY `/`-joined
    under ROOT, or None where there is none to read."""
    try:
        with open(
            under_root(root, f"{directory}/{GAPS}"),
            encoding="utf-8",
            errors="replace",
        ) as f:
            text = f.read()
    except OSError:
        return None
    return check_text(text)


def open_record_rows(root, directory):
    """`[(file, what is printed, item)]` for a work item's record on disk,
    DIRECTORY `/`-joined under ROOT.

    The rows `agentic settle --apply` refuses to take with a directory, and its
    dry run lists: every open row of `gaps.md`. Each is a claim with an
    answerer rather than a rule, and a directory taken with one loses it: the
    only record that a production workflow is red can sit in a retiring
    closing memo.

    The memo is read by `check_text`, as `agentic unverified` reads it. A memo
    that cannot be counted is one entry saying why, its item "", never zero
    rows: a count this cannot read is not a count of nothing. A directory with
    no `gaps.md` holds no row."""
    memo = _memo_of(root, directory)
    if memo is None:
        return []
    found = []
    if memo.errors:
        line, why = memo.errors[0]
        found.append((GAPS, f"cannot be read (line {line}: {why})", ""))
    found += [(GAPS, said(row), row.item) for row in memo.rows if is_open(row)]
    return found


def open_record_notices(root, directory):
    """`[(file, line, why)]` for each fence like a block in the work item's
    `gaps.md`, which is no row and decides nothing."""
    memo = _memo_of(root, directory)
    if memo is None:
        return []
    return [(GAPS, line, why) for line, why in memo.notices]
