#!/usr/bin/env python3
"""agentic correct: place the orchestrator's correction rows into a work
item's `frame/plan.md` *Judgments of the run*, so that no correction row is
written into the table by hand, and refuse a row while a part of the frame
it names stands as the commit it is compared with holds it.

  agentic correct <item> <correction file> [--since <commit>]

`<item>` is the work item's directory. `<correction file>` is a text file
outside the working tree holding one or more items in the item grammar of
`skills/settle/rule-changes.md` *Rule changes*, read through `lib/items.py`:
the line `- correct`, then one field to a line indented two spaces, a value
continuing on the lines below it indented four. Each item holds the five
fields `date`, `corrects`, `holds`, `grounds` and `against`, each once and
none empty. A blank line decides nothing.

Each line of `corrects` is one coordinate. It opens with a code span holding
a path from the work item's directory, joined with `/`, of a file that
stands there. Where the path is `frame/design.md` or `frame/plan.md`, one
space and `*<heading>*` follow the span, `<heading>` the whole text of a
level-2 heading the file holds in the working tree; a heading that holds
asterisks is matched whole, and of two headings the line could name, the
longer is the one named. What follows is the writer's, and nothing reads it.

The parts compared are `COMPARED`: `frame/design.md` *Rule changes* and
*Removes*, `frame/plan.md` *Phases* and *Operational impact*, and the file
`frame/questions.md` whole. A part under a heading is every line below the
heading up to the next heading of level 2 or higher, or the file's end. For
each `corrects` line that names one, the part in the working tree is
compared, line for line and with no line end read, with the part the commit
holds: HEAD, or the commit `--since` names, resolved in the work item's
checkout. Where they are equal the item is refused. Where git gives no copy
of the file at that commit, as for a work item git does not track or one
under a records root in the common git directory, or where git does not
answer, the part is named as not compared and refuses nothing.

For each item the command appends one row as the last row of the table
under `## Judgments of the run`, found through the reader of that table,
`skills/settle/scripts/settle.py#plan_rows`. The `Judgment` cell is
`Which frame statement this corrects: `, the lines of `corrects` joined by
`; `, `. In their place: ` and `holds`; the other cells are `date`, `grounds`
and `against`. In each value a line break lands as one space. A `|` is
written `\\|`, and the new text is read back through the same reader, so a
value the reader would not return as given is refused. The reader stops at
the first row it cannot read, so where the text does not read back, each
item's row is read back alone and only an item whose row fails alone is
named, with the reader's sentence; where every row reads back alone and not
together, every item is named. No row of the table
is read for what it says: a row whose `Judgment` cell is the one an item
composes refuses the item, so the same file run twice places its rows once.

The command refuses, each cause on its own stderr line, and writes nothing:
a line or an item the grammar refuses, an item of another kind and a file
with no item; a `corrects` line of another shape, a path the work item does
not hold, and a heading the file does not hold at level 2; a named part that
stands as the commit holds it; a plan with no `## Judgments of the run`, or
one whose table its reader does not read; a row the table already holds; and
a value that does not read back. The plan is replaced whole, through a file
beside it, so a run that stops leaves its old text or its new text. It makes
no commit.

Exit codes: 0 each row placed, 1 a refusal, 2 a file that cannot be read or
written, a directory that is not one, a `--since` git does not resolve, or
arguments argparse refuses. The plan is unchanged at 1 and at 2.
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
gitcmd = sibling.load("lib/gitcmd.py")
BLOCKS = sibling.load("lib/blocks.py")
TABLES = sibling.load("lib/tables.py")
ITEMS = sibling.load("lib/items.py")
# The heading reader of a document's sections, and the settle's reader of
# the table under `## Judgments of the run`.
RULES = sibling.load("skills/settle/scripts/rule_changes.py")
SETTLE = sibling.load("skills/settle/scripts/settle.py")

KIND = "correct"
DATE, CORRECTS, HOLDS, GROUNDS, AGAINST = (
    "date",
    "corrects",
    "holds",
    "grounds",
    "against",
)
FIELDS = (DATE, CORRECTS, HOLDS, GROUNDS, AGAINST)
# The words a correction row's `Judgment` cell opens with, and the words
# between the statements it names and what holds in their place.
OPENING = "Which frame statement this corrects: "
IN_THEIR_PLACE = ". In their place: "
# The files whose coordinate names a level-2 heading after the code span.
HEADED = (optin.DESIGN, optin.PLAN)
# The parts compared, each a file and the heading of its part, None for the
# file whole.
COMPARED = (
    (optin.DESIGN, "Rule changes"),
    (optin.DESIGN, "Removes"),
    (optin.PLAN, "Phases"),
    (optin.PLAN, "Operational impact"),
    (optin.QUESTIONS, None),
)
CODE_SPAN = re.compile(r"`([^`]+)`")

ITEM_KIND = "`- {kind}` is no item of a correction file, whose items are `- correct`"
NO_ITEM = "`{correction}` holds no `- correct` item, so nothing was placed"
LINE = "{correction}:{line}: {why}"
NO_SPAN = "`{said}` opens with no code span naming a file of the work item"
NO_FILE = "`{path}` names no file of the work item's directory `{item}`"
NO_HEADING = (
    "`{path}` is named with no `*<heading>*` after it, the whole text of one "
    "of its level-2 headings: {held}"
)
NOT_HELD = (
    "`{path}` holds no level-2 heading that `{said}` names in italics; its "
    "level-2 headings are: {held}"
)
UNCHANGED = (
    "{part} stands as {commit} holds it, so the row would correct a part "
    "not rewritten: rewrite the part first, take the line out where the part "
    "does not state the fact, or name with `--since` the commit before the "
    "one that rewrote it"
)
NOT_COMPARED = (
    "{part} was not compared, since {commit} gives no copy of it ({why}); "
    "the row is placed over it"
)
NOT_NAMED = "{part} was not compared, since {why}; the row is placed over it"
NO_COMMIT = "git names no commit to compare with ({why})"
NO_TABLE = "`{plan}` holds no `## {heading}`, so no row was placed"
UNREAD = "`{plan}`: {why}"
HELD = (
    "the table already holds this item's row, at line {at} of `{plan}`, so "
    "nothing was placed"
)
TWICE = "this item's row is the row of the item at line {first}"
READ_BACK = (
    "its row would not read back from `{plan}` as written, so a value holds "
    "text the table's reader does not return as given"
)
CANNOT_READ = "agentic correct: {path} could not be read ({why})"
CANNOT_WRITE = "agentic correct: {path} could not be written ({why})"
NOT_A_DIRECTORY = "agentic correct: {path} is not a directory"
NO_SINCE = "agentic correct: --since {since} names no commit git resolves ({why})"
SAYS = "agentic correct: {why}"


def _read(path):
    """The text of PATH with its line ends kept, or `(None, why)`."""
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return handle.read(), ""
    except (OSError, UnicodeDecodeError) as exc:
        return None, str(exc)


def _git(item, *args):
    """`(stdout, "")` of `git -C ITEM <args>`, or `(None, why)` where git did
    not answer or exited non-zero."""
    try:
        done = gitcmd.git(item, *args)
    except gitcmd.Failed as exc:
        return None, exc.line
    if done.returncode:
        said = (done.stderr or "").strip()
        return None, said.split("\n")[0] if said else (
            f"git {args[0]} exited {done.returncode}"
        )
    return done.stdout, ""


def resolve(item, revision):
    """`(commit, why)`: the commit REVISION names in ITEM's checkout, or
    `(None, why)` where git does not resolve it."""
    if revision.startswith("-"):
        return None, "git reads a revision that opens with `-` as an option"
    out, why = _git(item, "rev-parse", "--verify", "--quiet", f"{revision}^{{commit}}")
    if out is None or not out.strip():
        return None, why or "git printed no commit"
    return out.strip(), ""


def _level_two(lines):
    """The text of each live level-2 heading of LINES, in order."""
    return [text for _n, level, text in RULES.headings(lines) if level == 2]


def part(text, heading):
    """The part of TEXT under each level-2 HEADING, every line below the
    heading up to the next heading of level 2 or higher, as a tuple of line
    tuples with no line end; TEXT's lines whole where HEADING is None."""
    lines = BLOCKS.gfm_lines(text)
    if heading is None:
        return (tuple(lines),)
    marks = RULES.headings(lines)
    found = []
    for k, (n, level, said) in enumerate(marks):
        if level != 2 or said != heading:
            continue
        end = next((m for m, lv, _ in marks[k + 1 :] if lv <= 2), len(lines))
        found.append(tuple(lines[n + 1 : end]))
    return tuple(found)


def _bad_path(path):
    """Whether PATH is no path from the work item's directory joined with
    `/`: absolute, holding a `\\`, or holding an empty, `.` or `..` piece."""
    if "\\" in path or path.startswith("/") or re.match(r"[A-Za-z]:", path):
        return True
    return any(piece in ("", ".", "..") for piece in path.split("/"))


def coordinate(item, said):
    """`((path, heading), None)` for one `corrects` line SAID, HEADING None
    where the path takes none; or `(None, why)` where the line is no
    coordinate of the work item ITEM."""
    span = CODE_SPAN.match(said)
    if not span:
        return None, NO_SPAN.format(said=said)
    path, rest = span.group(1), said[span.end() :]
    if _bad_path(path) or not os.path.isfile(os.path.join(item, *path.split("/"))):
        return None, NO_FILE.format(path=path, item=item)
    if path not in HEADED:
        return (path, None), None
    text, why = _read(os.path.join(item, *path.split("/")))
    if text is None:
        return None, CANNOT_READ.format(path=path, why=why)
    held = _level_two(BLOCKS.gfm_lines(text))
    listed = ", ".join(f"`{h}`" for h in held) or "none"
    if not rest.startswith(" *"):
        return None, NO_HEADING.format(path=path, held=listed)
    named = [h for h in held if rest[1:].startswith(f"*{h}*")]
    if not named:
        return None, NOT_HELD.format(path=path, said=said, held=listed)
    return (path, max(named, key=len)), None


def _spelt(path, heading):
    """A part as a line names it: the path in a code span, and the heading
    in italics where it has one."""
    return f"`{path}`" + (f" *{heading}*" if heading else "")


def compare(item, path, heading, commit, label):
    """`(refusal, notice)` for the part HEADING of PATH, a file of ITEM,
    against COMMIT, a commit LABEL names; where git named none, COMMIT is
    None and LABEL says why. Each is None or one line."""
    shown = _spelt(path, heading)
    if commit is None:
        return None, NOT_NAMED.format(part=shown, why=label)
    theirs, why = _git(item, "show", f"{commit}:./{path}")
    if theirs is None:
        return None, NOT_COMPARED.format(part=shown, commit=label, why=why)
    ours, why = _read(os.path.join(item, *path.split("/")))
    if ours is None:
        return CANNOT_READ.format(path=path, why=why), None
    if part(ours, heading) == part(theirs, heading):
        return UNCHANGED.format(part=shown, commit=label), None
    return None, None


def _one_line(value):
    """VALUE with each line break landing as one space."""
    return " ".join(line.strip() for line in value.split("\n") if line.strip())


def cells(values):
    """The four cells of the row VALUES, an item's fields, gives."""
    named = "; ".join(
        said.strip() for said in values[CORRECTS].split("\n") if said.strip()
    )
    judgment = OPENING + named + IN_THEIR_PLACE + _one_line(values[HOLDS])
    return (
        _one_line(values[DATE]),
        judgment,
        _one_line(values[GROUNDS]),
        _one_line(values[AGAINST]),
    )


def _row(written):
    """The table line of the cells WRITTEN, each `|` written `\\|`."""
    escaped = (cell.replace("|", TABLES.ESCAPED_PIPE) for cell in written)
    return "| " + " | ".join(escaped) + " |"


def _coordinates(item, body):
    """`[(line, coordinate)]`: each line of ITEM's `corrects` value that is
    not blank, stripped, with its line in the file whose lines BODY gave."""
    numbers = [n for n, _line in body]
    first, parts = item["fields"][CORRECTS]
    at = numbers.index(first)
    return [
        (numbers[at + k], said.strip()) for k, said in enumerate(parts) if said.strip()
    ]


def read_items(text, correction):
    """`(items, refusals)`: each `- correct` item of the correction file
    TEXT, named CORRECTION, as `(line, values, [(line, coordinate)])`, and
    one line for each thing its grammar refuses."""
    body = [
        (n, line) for n, line in enumerate(BLOCKS.gfm_lines(text), 1) if line.strip()
    ]
    found, error = ITEMS.items(body)
    refusals, read = [], []
    if error:
        refusals.append(LINE.format(correction=correction, line=error[0], why=error[1]))
    for item in found:
        if item["kind"] != KIND:
            why = ITEM_KIND.format(kind=item["kind"])
            refusals.append(
                LINE.format(correction=correction, line=item["line"], why=why)
            )
            continue
        values, error = ITEMS.field_values(item, FIELDS, ())
        if error:
            refusals.append(
                LINE.format(correction=correction, line=error[0], why=error[1])
            )
            continue
        read.append((item["line"], values, _coordinates(item, body)))
    if not found and not error:
        refusals.append(NO_ITEM.format(correction=correction))
    return read, refusals


def _table_end(text):
    """The index in TEXT's lines of the last line of the table under
    `## Judgments of the run`: its last row, or its delimiter row where it
    holds none. TEXT is a plan `SETTLE.plan_rows` read with no refusal."""
    lines = BLOCKS.gfm_lines(text)
    (first, last), _ = RULES.section_lines(text, SETTLE.JUDGMENTS)
    section = lines[first - 1 : last]
    rows, _ = TABLES.gfm_table("\n".join(section), SETTLE.JUDGMENTS_HEADER)
    if rows:
        return first - 1 + rows[-1][0] - 1
    header = next(
        i
        for i, line in TABLES.unfenced(section)
        if TABLES.table_cells(line) == SETTLE.JUDGMENTS_HEADER
    )
    return first - 1 + header + 1


def _placed(text, written):
    """TEXT with a row for each of WRITTEN, cells, after the last line of
    its *Judgments of the run* table, each in WRITTEN's order, with the line
    end that line carries."""
    lines = BLOCKS.gfm_lines(text, keepends=True)
    at = _table_end(text)
    stripped = lines[at].rstrip("\r\n")
    ending = lines[at][len(stripped) :] or ("\r\n" if "\r\n" in text else "\n")
    lines[at] = stripped + ending
    lines[at + 1 : at + 1] = [_row(cells_of) + ending for cells_of in written]
    return "".join(lines)


def place(item, plan_text, plan_name, correction_text, correction, commit, label):
    """`(new text or None, refusals, notices, count)`: PLAN_TEXT, the plan
    PLAN_NAME of the work item ITEM, with the row of each item of
    CORRECTION_TEXT, the file CORRECTION, placed; None for the text where a
    refusal stands. COMMIT is the commit compared, LABEL its name, and None
    where git named none. Each refusal and notice is one line, without the
    command's name."""
    read, refusals = read_items(correction_text, correction)
    notices, written, lines = [], [], []
    for item_line, values, named in read:
        for line, said in named:

            def at(why, line=line):
                return LINE.format(correction=correction, line=line, why=why)

            found, why = coordinate(item, said)
            if found is None:
                refusals.append(at(why))
                continue
            path, heading = found
            if (path, heading) not in COMPARED:
                continue
            refusal, notice = compare(item, path, heading, commit, label)
            if refusal:
                refusals.append(at(refusal))
            if notice:
                notices.append(at(notice))
        written.append(cells(values))
        lines.append(item_line)
    marks = RULES.headings(BLOCKS.gfm_lines(plan_text))
    if not any(text == SETTLE.JUDGMENTS for _n, _lv, text in marks):
        refusals.append(NO_TABLE.format(plan=plan_name, heading=SETTLE.JUDGMENTS))
        return None, refusals, notices, 0
    rows, unread = SETTLE.plan_rows(plan_text)
    if unread:
        refusals += [UNREAD.format(plan=plan_name, why=why) for why in unread]
        return None, refusals, notices, 0
    held = {judgment: at for at, _d, judgment, _g, _a in rows}
    first = {}
    for line, cells_of in zip(lines, written, strict=True):
        judgment = cells_of[1]
        if judgment in held:
            why = HELD.format(at=held[judgment], plan=plan_name)
            refusals.append(LINE.format(correction=correction, line=line, why=why))
        elif judgment in first:
            why = TWICE.format(first=first[judgment])
            refusals.append(LINE.format(correction=correction, line=line, why=why))
        first.setdefault(judgment, line)
    if refusals:
        return None, refusals, notices, 0
    text = _placed(plan_text, written)
    after, unread = SETTLE.plan_rows(text)
    back = [tuple(cells_of) for _at, *cells_of in after[len(rows) :]]
    if unread or back != written:
        # The reader stops at the first row it cannot read and returns none
        # after it, so each row is read back alone under the plan as given,
        # and only a row that fails alone is named, with the reader's
        # sentence.
        for line, cells_of in zip(lines, written, strict=True):
            alone, why = SETTLE.plan_rows(_placed(plan_text, [cells_of]))
            own = [tuple(cells) for _at, *cells in alone[len(rows) :]]
            if why or own != [cells_of]:
                said = READ_BACK.format(plan=plan_name) + "".join(
                    f"; the reader says: {w}" for w in why
                )
                refusals.append(LINE.format(correction=correction, line=line, why=said))
        if not refusals:
            # Each row reads back alone and not beside the others, so no one
            # item is the cause: every item is named, with the reader's
            # sentences on the text whole.
            why = READ_BACK.format(plan=plan_name)
            refusals += [
                LINE.format(correction=correction, line=line, why=why) for line in lines
            ]
            refusals += [UNREAD.format(plan=plan_name, why=w) for w in unread]
    if refusals:
        return None, refusals, notices, 0
    return text, [], notices, len(written)


def _replace(path, text):
    """Replace the file at PATH with TEXT through a file beside it. Raises
    OSError, leaving PATH as it was."""
    mode = stat.S_IMODE(os.stat(path).st_mode)
    handle, staged = tempfile.mkstemp(
        dir=os.path.dirname(os.path.abspath(path)), prefix=".correct-", suffix=".tmp"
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


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="agentic correct",
        description="Place the correction rows of a correction file, one "
        "`- correct` item per row, as the last rows of a work item's "
        "`frame/plan.md` *Judgments of the run*. Refuses a row while a part "
        "of the frame its `corrects` lines name stands as HEAD, or the "
        "commit --since names, holds it, and writes nothing then.",
    )
    parser.add_argument("item", help="the work item's directory")
    parser.add_argument(
        "correction", help="the correction file: `- correct` items, outside the tree"
    )
    parser.add_argument(
        "--since",
        metavar="COMMIT",
        help="compare the named parts with this commit in place of HEAD",
    )
    args = parser.parse_args(argv)
    if not os.path.isdir(args.item):
        print(NOT_A_DIRECTORY.format(path=args.item), file=sys.stderr)
        return 2
    plan = os.path.join(args.item, *optin.PLAN.split("/"))
    plan_text, why = _read(plan)
    if plan_text is None:
        print(CANNOT_READ.format(path=plan, why=why), file=sys.stderr)
        return 2
    correction_text, why = _read(args.correction)
    if correction_text is None:
        print(CANNOT_READ.format(path=args.correction, why=why), file=sys.stderr)
        return 2
    if args.since is not None:
        commit, why = resolve(args.item, args.since)
        if commit is None:
            print(NO_SINCE.format(since=args.since, why=why), file=sys.stderr)
            return 2
        label = f"`{args.since}` ({commit[:12]})"
    else:
        commit, why = resolve(args.item, "HEAD")
        label = f"HEAD ({commit[:12]})" if commit else NO_COMMIT.format(why=why)
    text, refusals, notices, count = place(
        args.item,
        plan_text,
        optin.PLAN,
        correction_text,
        args.correction,
        commit,
        label,
    )
    for line in notices:
        print(SAYS.format(why=line), file=sys.stderr)
    if text is None:
        for line in refusals:
            print(SAYS.format(why=line), file=sys.stderr)
        return 1
    try:
        _replace(plan, text)
    except OSError as exc:
        print(CANNOT_WRITE.format(path=plan, why=exc), file=sys.stderr)
        return 2
    noun = "correction row" if count == 1 else "correction rows"
    print(f"agentic correct: placed {count} {noun} in {plan}")
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
