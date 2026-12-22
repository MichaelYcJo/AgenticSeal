#!/usr/bin/env python3
"""agentic open-row: write one row block of a work item's closing memo from
the kind of the row and the coordinate it names, so that no `answerer:` value
is spelt by hand.

  agentic open-row <item> --row <text> --answer later-act --phase <N> [--words <text>]
  agentic open-row <item> --row <text> --answer broad-run [--words <text>]
  agentic open-row <item> --row <text> --answer pr-checks --workflow <path> [--words <text>]
  agentic open-row <item> --row <text> --answer before-preflight [--words <text>]
  agentic open-row <item> --nothing --why <text>

`<item>` is the work item's directory, and the memo is its `gaps.md`, read
through `lib/gaps.py#check_text`, the reader of `agentic unverified`, of
`agentic settle` and of the records arm. The command writes one row block:
`unverified:` with one more than the highest id the memo holds, or 1;
`item: <text>`; `answerer: ` followed by the opening of the kind, as
`lib/answerer.py#spelt` spells it with the coordinate filled in, alone or
followed by a colon, a space and `<words>`, the writer's own words, which no
script reads; and `state: open`. The block stands after the memo's last block,
with a blank line on each side. An `unverified: none` block gives way to it,
and where no `gaps.md` stands, the memo is written from
`templates/records/sdd-gaps.md`, titled with the work item's directory name
and without the section of the ladder's second rung, the row in place of the
template's block. `--nothing` writes the block `unverified: none` with
`grounds: <text>` from `--why`, which it requires, and refuses a memo that
holds a row.

**The coordinate is resolved before anything is written**, by the resolution
the records arm gives it (`skills/verify/scripts/gate_records.py#Coordinates`):
`later-act` names a phase that the `## Phases` table of `frame/plan.md`,
read as `agentic path` reads it, holds once, and `pr-checks` names a file
that stands at `<path>` under the repository's top.

**It refuses at exit 1, writing nothing**, each cause on its own stderr line:
a phase `## Phases` does not hold once; a workflow path where no file stands;
a text an open row's `item:` holds, or that holds an open row's, so that
`agentic close-row` finds each row by its own text; a line break in the text, the words or
the reason; a text a block's value cannot hold, such as one that opens with
white space or is a placeholder between `<` and `>` alone; a path of this
machine that `agentic pr-body` refuses in a record (`lib/machine_paths.py`); a
memo its reader reads as `old form`, `unread` or `no block`; a `--nothing` over
a memo that holds a row; and a memo the reader does not return as written, the
new row with the values given and every other row as it gave it. The repository is the one that holds the work item
in its tree; where none does and the work item stands under the common git
directory of the repository the caller stands in, as one of a records root in
local mode does, it is that repository.

The memo is replaced whole, through a file beside it, so a run that stops
leaves its old text or its new text. The command makes no commit and takes no
lock.

Exit codes: 0 the row written; 1 a refusal; 2 a file that cannot be read or
written, a directory that is not one, or arguments argparse refuses. The memo
is unchanged at 1 and at 2.
"""

import argparse
import os
import re
import stat
import sys
import tempfile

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
BLOCKS = sibling.load("lib/blocks.py")
READER = sibling.load("lib/lines.py")
FIELDS = sibling.load("lib/fields.py")
GAPS = sibling.load("lib/gaps.py")
ANSWERER = sibling.load("lib/answerer.py")
MACHINE = sibling.load("lib/machine_paths.py")
CLOSE = sibling.load("skills/implement/scripts/close_row.py")
GATE = sibling.load("skills/verify/scripts/gate_records.py")

# What `--answer` takes, and the opening each kind writes.
KINDS = {
    "later-act": ANSWERER.LATER_ACT,
    "broad-run": ANSWERER.BROAD_RUN,
    "pr-checks": ANSWERER.CHECKS,
    "before-preflight": ANSWERER.BEFORE,
}
TEMPLATE = os.path.join(LIB, "..", "templates", "records", "sdd-gaps.md")
# The template's title line and its second-rung section, which this command
# replaces and drops.
TITLE_HOLE = "<work item>"
SECOND_RUNG = "## Scope confirmation"
PHASE_DIGITS = re.compile(r"[0-9]+")

NO_TOP = "git names no repository holding the work item ({why})"
LINE_BREAK = "{what} holds a line break, which a block of the memo cannot hold"
EMPTY = "{what} is empty"
MEMO = "`{memo}`:{line}: {why}"
HELD = (
    "the text `{text}` and the `item:` value of the open row at line {line} of "
    "`{memo}` hold one the other, so `agentic close-row` would find two rows "
    "by the shorter text: give text that no open row holds and that holds no "
    "open row's"
)
HOLDS_ROWS = (
    "`{memo}` holds a row, which the `unverified: none` block would stand "
    "beside: a row leaves the memo by being closed, never by being deleted"
)
MACHINE_PATH = (
    "the new block would name {what}, which `agentic pr-body` refuses in a "
    "record: name it from the repository's top, or with a placeholder"
)
READ_BACK = (
    "the memo's reader does not return the new block as written, so the text "
    "holds what a block's value cannot hold{why}"
)
NO_PHASE_ONCE = "the `## Phases` table of `{plan}` holds phase {number} {times} times"
OPENED = "agentic open-row: opened the row at line {line} of {memo}"
WROTE_NOTHING = "agentic open-row: wrote the `unverified: none` block in {memo}"
SAYS = "agentic open-row: {why}"
CANNOT_READ = "agentic open-row: {path} could not be read ({why})"
CANNOT_WRITE = "agentic open-row: {path} could not be written ({why})"
NOT_A_DIRECTORY = "agentic open-row: {path} is not a directory"
NO_TEMPLATE = "agentic open-row: {path} could not be read ({why}), so no memo was begun"


def _read(path):
    """`(text, why)` of PATH with its line ends kept; `(None, "")` where no
    file stands there, and `(None, why)` where it cannot be read."""
    if not os.path.exists(path):
        return None, ""
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return handle.read(), ""
    except (OSError, UnicodeDecodeError) as exc:
        return None, str(exc)


def _replace(path, text):
    """Write TEXT at PATH through a file beside it, which replaces PATH, a
    file already there keeping its mode. Raises OSError, leaving PATH as it
    was."""
    try:
        mode = stat.S_IMODE(os.stat(path).st_mode)
    except FileNotFoundError:
        mode = 0o644
    handle, staged = tempfile.mkstemp(
        dir=os.path.dirname(os.path.abspath(path)), prefix=".open-row-", suffix=".tmp"
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="") as out:
            out.write(text)
        os.chmod(staged, mode)
        os.replace(staged, path)
    except BaseException:
        if os.path.exists(staged):
            os.remove(staged)
        raise


def answerer_value(kind, coordinate, words):
    """The `answerer:` value of the row: the opening of KIND with COORDINATE,
    then `: ` and WORDS where WORDS is not None. ValueError where
    `lib/answerer.py#spelt` refuses the coordinate."""
    said = ANSWERER.spelt(KINDS[kind], coordinate)
    return said if words is None else f"{said}: {words}"


def row_pairs(ident, item, answerer):
    """The `(key, value)` pairs of a new open row's block."""
    return [
        (FIELDS.UNVERIFIED, str(ident)),
        (FIELDS.ITEM, item),
        (FIELDS.ANSWERER, answerer),
        (FIELDS.STATE, FIELDS.OPEN),
    ]


def none_pairs(grounds):
    return [(FIELDS.UNVERIFIED, FIELDS.NONE_ID), (FIELDS.GROUNDS, grounds)]


def breaks(**texts):
    """One refusal for each of TEXTS, named by its keyword, that holds a line
    break or is blank."""
    found = []
    for what, text in texts.items():
        if text is None:
            continue
        if "\n" in text or "\r" in text:
            found.append(LINE_BREAK.format(what=what))
        elif not text.strip():
            found.append(EMPTY.format(what=what))
    return found


def top_of(item, cwd):
    """`(top, why)`: the top of the repository that holds ITEM in its tree, or
    that CWD stands in where ITEM stands under its common git directory; else
    `(None, why)`."""
    top, why = CLOSE.top_of(item)
    if top is not None:
        return top, ""
    top, local = CLOSE.common_top(item, cwd)
    if top is None:
        return None, f"{why}; {local}"
    return top, ""


def phase_refusal(item, number):
    """Why `a later act, phase NUMBER` does not resolve, or None: the arm's
    resolution (`gate_records.py#Coordinates.phase`), and the table holding the
    phase once, as `run_path.py` reads its rows."""
    r = GATE.readers()
    why = GATE.Coordinates(r, "", item).phase(number)
    if why:
        return why
    path = r.path
    text, _why = _read(os.path.join(item, r.optin.PLAN))
    rows, _said = path._section_table(text, path.PLAN_PHASES, path._phase_header(text))
    held = [cells for _line, cells in rows if cells[0] == str(int(number))]
    if len(held) != 1:
        return NO_PHASE_ONCE.format(
            plan=r.optin.PLAN, number=int(number), times=len(held)
        )
    return None


def coordinate_refusal(item, top, kind, coordinate):
    """Why the coordinate of KIND does not resolve, or None."""
    if kind == "later-act":
        return phase_refusal(item, coordinate)
    if kind == "pr-checks":
        found = ANSWERER.Answerer(ANSWERER.CHECKS, coordinate)
        r = GATE.readers()
        return GATE.Coordinates(r, top, item)(found)
    return None


def eol_of(lines):
    """The line end the first line that has one carries."""
    for line in lines:
        stripped = line.rstrip("\r\n")
        if stripped != line:
            return line[len(stripped) :]
    return "\n"


def block_lines(eol, block):
    """BLOCK, the text `lib/fields.py#assemble` gives, as lines with EOL."""
    return [line + eol for line in BLOCKS.gfm_lines(block)]


def with_block(text, block):
    """TEXT, a memo the reader counts, with BLOCK written: in place of the
    `unverified: none` block where it holds one, otherwise after its last
    block, with a blank line on each side."""
    lines = BLOCKS.gfm_lines(text, keepends=True)
    eol = eol_of(lines)
    found = GAPS.check_text(text).blocks
    nones = [b for b in found if GAPS.none_block(b)]
    if nones:
        lines[nones[0].line - 1 : nones[0].end] = block_lines(eol, block)
        return "".join(lines)
    end = found[-1].end
    if not lines[end - 1].endswith(("\n", "\r")):
        lines[end - 1] += eol
    new = [eol, *block_lines(eol, block)]
    if end < len(lines) and lines[end].strip():
        new.append(eol)
    lines[end:end] = new
    return "".join(lines)


def begun(title, block):
    """`(text, why)`: the template's text as a memo of the work item TITLE
    names, without its second-rung section and with BLOCK in place of the
    template's block, or `(None, why)`."""
    try:
        with open(TEMPLATE, encoding="utf-8", newline="") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        return None, NO_TEMPLATE.format(path=TEMPLATE, why=exc)
    lines = BLOCKS.gfm_lines(text, keepends=True)
    kept, skipping = [], False
    for line in lines:
        if READER.heading_level(line) is not None:
            skipping = line.strip() == SECOND_RUNG
        if not skipping:
            kept.append(line)
    text = "".join(kept).replace(TITLE_HOLE, title, 1)
    lines = BLOCKS.gfm_lines(text, keepends=True)
    found = FIELDS.read(text, FIELDS.MEMO)
    template = BLOCKS.walk(BLOCKS.gfm_lines(text)).opens
    starts = sorted(i for i in template if lines[i].rstrip("\r\n") in FIELDS.OPENERS)
    if len(starts) != 1 or len(found.blocks) > 1:
        return None, "the template holds no one `aicd` block"
    first = starts[0]
    last = first + 1
    while last < len(lines) and lines[last].rstrip("\r\n") != FIELDS.FENCE:
        last += 1
    lines[first : last + 1] = block_lines(eol_of(lines), block)
    return "".join(lines), ""


def composed(memo_text, title, block):
    """`(text, why)`: the memo with BLOCK written, as a begun memo where
    MEMO_TEXT is None."""
    if memo_text is None:
        return begun(title, block)
    return with_block(memo_text, block), ""


def reads_back(before, after, new):
    """None where the memo's reader gives AFTER as BEFORE with the row NEW,
    `(id, item, answerer)`, open and every other row as it gave it, or, where
    NEW is None, as `none`; otherwise the reason, for `READ_BACK`."""
    memo = GAPS.check_text(after)
    if memo.errors:
        return "".join(
            f"; the reader says at line {n}: {why}" for n, why in memo.errors
        )
    if new is None:
        return None if memo.reading == GAPS.NONE else ""
    old = GAPS.check_text(before).rows if before is not None else []
    values = [row[1:6] for row in memo.rows]
    added = (new[0], new[1], new[2], FIELDS.OPEN, None)
    if memo.reading != GAPS.ROWS or values != [row[1:6] for row in old] + [added]:
        return ""
    return None


def refusals_for(args, memo, memo_text, cwd):
    """`(refusals, after, line)`: one line for each cause the row is refused
    for, without the command's name, and where none, the memo as it is to be
    written and the line of the new row (0 for the `unverified: none`
    block)."""
    refusals = []
    nothing = args.nothing
    if nothing:
        refusals += breaks(**{"the reason": args.why})
    else:
        refusals += breaks(**{"the text": args.row, "the words": args.words})
    held = GAPS.check_text(memo_text or "")
    if memo_text is not None:
        refusals += [MEMO.format(memo=memo, line=n, why=why) for n, why in held.errors]
    rows = held.rows
    top, why = top_of(args.item, cwd)
    if top is None:
        refusals.append(NO_TOP.format(why=why))
    if nothing:
        if memo_text is not None and not held.errors and rows:
            refusals.append(HOLDS_ROWS.format(memo=memo))
    else:
        for row in rows:
            if GAPS.is_open(row) and (args.row in row.item or row.item in args.row):
                refusals.append(HELD.format(line=row.line, memo=memo, text=args.row))
        if args.answer == "later-act":
            if not PHASE_DIGITS.fullmatch(args.phase or "") or int(args.phase) < 1:
                refusals.append(f"`{args.phase}` is no phase number of a plan")
        elif args.answer == "pr-checks" and (
            "`" in args.workflow or "\n" in args.workflow or "\r" in args.workflow
        ):
            refusals.append(f"a block cannot hold the path {args.workflow!r}")
    if refusals:
        return refusals, None, 0
    new = None
    if nothing:
        pairs = none_pairs(args.why)
    else:
        coordinate = {"later-act": args.phase, "pr-checks": args.workflow}.get(
            args.answer
        )
        if args.answer == "later-act":
            coordinate = str(int(coordinate))
        try:
            second = answerer_value(args.answer, coordinate, args.words)
        except ValueError as exc:
            return [str(exc)], None, 0
        why = coordinate_refusal(args.item, top, args.answer, coordinate)
        if why:
            return [why], None, 0
        ident = max((row.id for row in rows), default=0) + 1
        new = (ident, args.row, second)
        pairs = row_pairs(*new)
    try:
        block = FIELDS.assemble(pairs, FIELDS.MEMO)
    except ValueError as exc:
        return [READ_BACK.format(why=f"; {exc}")], None, 0
    named, _notes = MACHINE.readings(top)
    found = MACHINE.named_in(block, named)
    if found:
        what = " and ".join(MACHINE.NAMES[kind] for kind in found[0][1])
        return [MACHINE_PATH.format(what=what)], None, 0
    title = os.path.basename(os.path.realpath(args.item))
    after, said = composed(memo_text, title, block)
    if after is None:
        return [said], None, 0
    why = reads_back(memo_text, after, new)
    if why is not None:
        return [READ_BACK.format(why=why)], None, 0
    line = 0 if nothing else GAPS.check_text(after).rows[-1].line
    return [], after, line


def parser():
    """The argument parser."""
    parser = argparse.ArgumentParser(
        prog="agentic open-row",
        description="Write one open row block of a work item's gaps.md, its "
        "`answerer:` value opening as `lib/answerer.py` spells the kind with "
        "its coordinate filled in, or write the `unverified: none` block. "
        "Refuses, and writes nothing, where the coordinate does not resolve, "
        "the text is one an open row holds, a text holds a line break or a "
        "path of this machine, or the memo's reader would not return the "
        "block as written.",
    )
    parser.add_argument("item", help="the work item's directory")
    parser.add_argument(
        "--row",
        metavar="TEXT",
        help="the row's `item:` value: what was not verified",
    )
    parser.add_argument(
        "--answer",
        choices=sorted(KINDS),
        help="the kind of the row: later-act, broad-run, pr-checks or before-preflight",
    )
    parser.add_argument(
        "--phase", metavar="N", help="the phase a later act applies a promise first"
    )
    parser.add_argument(
        "--workflow",
        metavar="PATH",
        help="the workflow file, from the repository's top, that runs the cases",
    )
    parser.add_argument(
        "--words",
        metavar="TEXT",
        help="the writer's own words after the opening's colon",
    )
    parser.add_argument(
        "--nothing",
        action="store_true",
        help="write the `unverified: none` block, which needs --why",
    )
    parser.add_argument(
        "--why", metavar="TEXT", help="the `grounds:` of the `unverified: none` block"
    )
    return parser


def checked(argv):
    """The parsed arguments of ARGV, argparse refusing, at exit 2, each
    combination of them no form of the command allows."""
    p = parser()
    args = p.parse_args(argv)
    if args.nothing:
        if args.why is None:
            p.error("--nothing needs --why, which the block writes as `grounds:`")
        for flag in ("row", "answer", "phase", "workflow", "words"):
            if getattr(args, flag) is not None:
                p.error(f"--nothing takes no --{flag}")
    else:
        if args.row is None or args.answer is None:
            p.error("give --row and --answer, or --nothing")
        if args.why is not None:
            p.error("--why belongs to --nothing")
        if (args.answer == "later-act") != (args.phase is not None):
            p.error("--phase belongs to --answer later-act, which needs it")
        if (args.answer == "pr-checks") != (args.workflow is not None):
            p.error("--workflow belongs to --answer pr-checks, which needs it")
    return args


def main(argv=None):
    """The command. Returns the exit code."""
    args = checked(sys.argv[1:] if argv is None else list(argv))
    if not os.path.isdir(args.item):
        print(NOT_A_DIRECTORY.format(path=args.item), file=sys.stderr)
        return 2
    memo = os.path.join(args.item, optin.GAPS)
    text, why = _read(memo)
    if why:
        print(CANNOT_READ.format(path=memo, why=why), file=sys.stderr)
        return 2
    refusals, after, line = refusals_for(args, memo, text, os.getcwd())
    if refusals:
        for said in refusals:
            print(SAYS.format(why=said), file=sys.stderr)
        return 1
    try:
        _replace(memo, after)
    except OSError as exc:
        print(CANNOT_WRITE.format(path=memo, why=exc), file=sys.stderr)
        return 2
    if args.nothing:
        print(WROTE_NOTHING.format(memo=memo))
    else:
        print(OPENED.format(line=line, memo=memo))
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
