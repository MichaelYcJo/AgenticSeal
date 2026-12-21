#!/usr/bin/env python3
"""agentic open-row: write one open row of a work item's closing memo from
the kind of the row and the coordinate it names, so that no `Who must answer`
cell is spelt by hand.

  agentic open-row <item> --row <text> --answer later-act --phase <N> [--words <text>]
  agentic open-row <item> --row <text> --answer broad-run [--words <text>]
  agentic open-row <item> --row <text> --answer pr-checks --workflow <path> [--words <text>]
  agentic open-row <item> --row <text> --answer before-preflight [--words <text>]
  agentic open-row <item> --nothing [--why <text>]

`<item>` is the work item's directory, and the memo is its `gaps.md`, read
through `lib/gaps.py#check_text`, the reader of `agentic unverified`, of
`agentic settle` and of the records arm. The command writes in `## Not
verified` one row whose Item cell is `<text>` and whose second cell is the
opening of the kind, as `lib/answerer.py#spelt` spells it with the
coordinate filled in, alone or followed by a colon, a space and `<words>`,
the writer's own words, which no script reads. A `|` in either cell is
written `\\|`, which the table's reader gives back as `|`. The new row is the
table's last. Where the memo stands as the no-change block, the block gives
way to the table, and where no `gaps.md` stands, the memo is written from
`templates/records/sdd-gaps.md`, titled with the work item's directory name
and without the section of the ladder's second rung, the row in place of the
placeholder row. `--nothing` writes the no-change block, with `why:` where
`--why` gives it, and refuses a section that holds a row.

**The coordinate is resolved before anything is written**, by the resolution
the records arm gives it (`skills/verify/scripts/gate_records.py#Coordinates`):
`later-act` names a phase that the `## Phases` table of `frame/plan.md`,
read as `agentic path` reads it, holds once, and `pr-checks` names a file
that stands at `<path>` under the repository's top.

**It refuses at exit 1, writing nothing**, each cause on its own stderr line:
a phase `## Phases` does not hold once; a workflow path where no file stands;
a text an open row's Item cell holds, or that holds an open row's, so that
`agentic close-row` finds each row by its own text; a line break in the text, the words or
the reason; a path of this machine that `agentic pr-body` refuses in a record
(`lib/machine_paths.py`); a memo its reader refuses; a `--nothing` over a
section that holds a row; and a memo the reader does not return as written,
the new row, as the table's last open row, with the cells given and every
other row as it gave it. The repository is the one that holds the work item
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
TABLES = sibling.load("lib/tables.py")
GAPS = sibling.load("lib/gaps.py")
ITEMS = sibling.load("lib/items.py")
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
# The template's title line, its second-rung section and its placeholder
# row, which this command replaces.
TITLE_HOLE = "<work item>"
SECOND_RUNG = "## Scope confirmation"
PLACEHOLDER = "| <what was not verified> |"
HEADER_LINES = ("| Item | Who must answer |", "|---|---|")
PHASE_DIGITS = re.compile(r"[0-9]+")

NO_TOP = "git names no repository holding the work item ({why})"
LINE_BREAK = "{what} holds a line break, which a row of the memo cannot hold"
EMPTY = "{what} is empty"
MEMO = "`{memo}`:{line}: {why}"
HELD = (
    "the text `{text}` and the Item cell of the open row at line {line} of "
    "`{memo}` hold one the other, so `agentic close-row` would find two rows "
    "by the shorter text: give text that no open row holds and that holds no "
    "open row's"
)
HOLDS_ROWS = (
    "`{memo}` holds a row in `## Not verified`, which the no-change block "
    "would take out: a row leaves the memo by being closed, never by being "
    "deleted"
)
MACHINE_PATH = (
    "the new row would name {what}, which `agentic pr-body` refuses in a "
    "record: name it from the repository's top, or with a placeholder"
)
READ_BACK = (
    "the memo's reader does not return the new row as written, so the text "
    "holds what a cell of the table cannot hold{why}"
)
NO_PHASE_ONCE = "the `## Phases` table of `{plan}` holds phase {number} {times} times"
OPENED = "agentic open-row: opened the row at line {line} of {memo}"
WROTE_NOTHING = "agentic open-row: wrote the no-change block in {memo}"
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


def row_line(text, second):
    """The table line of the open row whose Item cell is TEXT and whose second
    cell is SECOND, each `|` written `\\|`."""
    escaped = (cell.replace("|", TABLES.ESCAPED_PIPE) for cell in (text, second))
    return "| " + " | ".join(escaped) + " |"


def second_cell(kind, coordinate, words):
    """The second cell of the row: the opening of KIND with COORDINATE, then
    `: ` and WORDS where WORDS is not None. ValueError where
    `lib/answerer.py#spelt` refuses the coordinate."""
    said = ANSWERER.spelt(KINDS[kind], coordinate)
    return said if words is None else f"{said}: {words}"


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


def section_bounds(text):
    """`(lines, start, end)`: TEXT's lines with their ends, the index of the
    line of the heading of `## Not verified`, and the index its section ends
    at, the next heading's or the text's end; None where the reader finds no
    one such section."""
    lines = BLOCKS.gfm_lines(text, keepends=True)
    readable = READER.readable(text)
    found = READER.sections(readable, GAPS.HEADING)
    if len(found) != 1:
        return None
    start = found[0]
    end = len(readable)
    for index, _heading in READER.headings(readable):
        if index > start:
            end = index
            break
    return lines, start, end


def eol_of(lines):
    """The line end the first line that has one carries."""
    for line in lines:
        stripped = line.rstrip("\r\n")
        if stripped != line:
            return line[len(stripped) :]
    return "\n"


def table_lines(eol, body):
    """The header, the separator and BODY, each a line of the table with EOL."""
    return [line + eol for line in HEADER_LINES] + [line + eol for line in body]


def with_table(text, new):
    """TEXT with the table line NEW as the last row of `## Not verified`, the
    no-change block giving way to the table; None where the section is not
    found."""
    found = section_bounds(text)
    if found is None:
        return None
    lines, start, end = found
    eol = eol_of(lines)
    body = [(i, line) for i, line in enumerate(lines[start + 1 : end], start + 1)]
    content = [(i, line) for i, line in body if line.strip()]
    if content and ITEMS.opens_the_block(content[0][1].rstrip("\r\n")):
        first, last = content[0][0], content[-1][0]
        lines[first : last + 1] = table_lines(eol, [new])
        return "".join(lines)
    if not content:
        return None
    last = content[-1][0]
    if not lines[last].endswith(("\n", "\r")):
        lines[last] += eol
    lines.insert(last + 1, new + eol)
    return "".join(lines)


def with_block(text, why):
    """TEXT with `## Not verified` holding the no-change block alone, with
    `why:` where WHY is not None; None where the section is not found."""
    found = section_bounds(text)
    if found is None:
        return None
    lines, start, end = found
    eol = eol_of(lines)
    block = [f"- {ITEMS.NOTHING}{eol}"]
    if why is not None:
        block.append(f"  {ITEMS.WHY}: {why}{eol}")
    content = [i for i in range(start + 1, end) if lines[i].strip()]
    first, last = (content[0], content[-1]) if content else (start + 1, start)
    if not content:
        block = [eol, *block, eol]
    lines[first : last + 1] = block
    return "".join(lines)


def begun(title):
    """`(text, why)`: the template's text as a memo of the work item TITLE
    names, without its second-rung section, or `(None, why)`."""
    try:
        with open(TEMPLATE, encoding="utf-8", newline="") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        return None, str(exc)
    lines = BLOCKS.gfm_lines(text, keepends=True)
    kept, skipping = [], False
    for line in lines:
        if READER.heading_level(line) is not None:
            skipping = line.strip() == SECOND_RUNG
        if not skipping:
            kept.append(line)
    return "".join(kept).replace(TITLE_HOLE, title, 1), ""


def with_placeholder_replaced(text, replacement):
    """TEXT, a begun memo, with the section `## Not verified` holding the
    lines REPLACEMENT in place of the template's table; None where it is not
    found."""
    found = section_bounds(text)
    if found is None:
        return None
    lines, start, end = found
    content = [i for i in range(start + 1, end) if lines[i].strip()]
    if not content:
        return None
    lines[content[0] : content[-1] + 1] = replacement
    return "".join(lines)


def composed(memo_text, title, new, nothing, why):
    """`(text, why)`: the memo with the row NEW added, or with the no-change
    block where NOTHING, as a begun memo where MEMO_TEXT is None."""
    if memo_text is None:
        text, said = begun(title)
        if text is None:
            return None, NO_TEMPLATE.format(path=TEMPLATE, why=said)
        eol = eol_of(BLOCKS.gfm_lines(text, keepends=True))
        if nothing:
            block = [f"- {ITEMS.NOTHING}{eol}"]
            if why is not None:
                block.append(f"  {ITEMS.WHY}: {why}{eol}")
            replacement = block
        else:
            replacement = table_lines(eol, [new])
        after = with_placeholder_replaced(text, replacement)
        return after, "" if after else "the template holds no `## Not verified` table"
    after = with_block(memo_text, why) if nothing else with_table(memo_text, new)
    return after, "" if after is not None else "the memo holds no section to write in"


def reads_back(before, after, text, second):
    """None where the memo's reader gives AFTER as BEFORE with one open row
    more, the last, whose cells are TEXT and SECOND, and every other row as it
    gave it; otherwise the reason, for `READ_BACK`."""
    open_before, closed_before, _errors = GAPS.check_text(before or "")
    open_after, closed_after, errors = GAPS.check_text(after)
    if errors:
        return "".join(f"; the reader says at line {n}: {why}" for n, why in errors)
    if (
        [entry[1:] for entry in open_after[:-1]] != [entry[1:] for entry in open_before]
        or len(open_after) != len(open_before) + 1
        or open_after[-1][1:] != (text, second)
        or [entry[1:] for entry in closed_after]
        != [entry[1:] for entry in closed_before]
    ):
        return ""
    return None


def reads_empty(after):
    """None where the memo's reader gives AFTER no row and no refusal; else
    the reason, for `READ_BACK`."""
    open_after, closed_after, errors = GAPS.check_text(after)
    if errors:
        return "".join(f"; the reader says at line {n}: {why}" for n, why in errors)
    if open_after or closed_after:
        return ""
    return None


def refusals_for(args, memo, memo_text, cwd):
    """`(refusals, after, line)`: one line for each cause the row is refused
    for, without the command's name, and where none, the memo as it is to be
    written and the line of the new row (0 for the no-change block)."""
    refusals = []
    nothing = args.nothing
    if nothing:
        refusals += breaks(**{"the reason": args.why})
    else:
        refusals += breaks(**{"the text": args.row, "the words": args.words})
    open_rows, closed_rows, errors = GAPS.check_text(memo_text or "")
    if memo_text is not None:
        refusals += [MEMO.format(memo=memo, line=n, why=why) for n, why in errors]
    top, why = top_of(args.item, cwd)
    if top is None:
        refusals.append(NO_TOP.format(why=why))
    if nothing:
        if memo_text is not None and not errors and (open_rows or closed_rows):
            refusals.append(HOLDS_ROWS.format(memo=memo))
    else:
        for line, item, _who in open_rows:
            if args.row in item or item in args.row:
                refusals.append(HELD.format(line=line, memo=memo, text=args.row))
        if args.answer == "later-act":
            if not PHASE_DIGITS.fullmatch(args.phase or "") or int(args.phase) < 1:
                refusals.append(f"`{args.phase}` is no phase number of a plan")
        elif args.answer == "pr-checks" and (
            "`" in args.workflow or "\n" in args.workflow or "\r" in args.workflow
        ):
            refusals.append(f"a cell cannot hold the path {args.workflow!r}")
    if refusals:
        return refusals, None, 0
    second = None
    if not nothing:
        coordinate = {"later-act": args.phase, "pr-checks": args.workflow}.get(
            args.answer
        )
        if args.answer == "later-act":
            coordinate = str(int(coordinate))
        try:
            second = second_cell(args.answer, coordinate, args.words)
        except ValueError as exc:
            return [str(exc)], None, 0
        why = coordinate_refusal(args.item, top, args.answer, coordinate)
        if why:
            return [why], None, 0
        new = row_line(args.row, second)
    else:
        new = ""
    named, _notes = MACHINE.readings(top)
    found = MACHINE.named_in(args.why or "" if nothing else new, named)
    if found:
        what = " and ".join(MACHINE.NAMES[kind] for kind in found[0][1])
        return [MACHINE_PATH.format(what=what)], None, 0
    title = os.path.basename(os.path.realpath(args.item))
    after, said = composed(memo_text, title, new, nothing, args.why)
    if after is None:
        return [READ_BACK.format(why=f"; {said}")], None, 0
    why = (
        reads_empty(after)
        if nothing
        else reads_back(memo_text, after, args.row, second)
    )
    if why is not None:
        return [READ_BACK.format(why=why)], None, 0
    line = 0 if nothing else GAPS.check_text(after)[0][-1][0]
    return [], after, line


def parser():
    """The argument parser."""
    parser = argparse.ArgumentParser(
        prog="agentic open-row",
        description="Write one open row of a work item's gaps.md `## Not "
        "verified`, its `Who must answer` cell opening as `lib/answerer.py` "
        "spells the kind with its coordinate filled in, or write the "
        "no-change block. Refuses, and writes nothing, where the coordinate "
        "does not resolve, the text is one an open row holds, a text holds a "
        "line break or a path of this machine, or the memo's reader would "
        "not return the row as written.",
    )
    parser.add_argument("item", help="the work item's directory")
    parser.add_argument(
        "--row",
        metavar="TEXT",
        help="the row's Item cell: what was not verified",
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
        help="write the no-change block in place of the table",
    )
    parser.add_argument(
        "--why", metavar="TEXT", help="the reason of the no-change block"
    )
    return parser


def checked(argv):
    """The parsed arguments of ARGV, argparse refusing, at exit 2, each
    combination of them no form of the command allows."""
    p = parser()
    args = p.parse_args(argv)
    if args.nothing:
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
