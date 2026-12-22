#!/usr/bin/env python3
"""agentic replace: replace one exact text in a work item's record, and name
the places the stale-copies look finds still holding the words it replaced.

  agentic replace <record> <<'EOF'
  the old text
  <<< with >>>
  the new text
  EOF

`<record>` is the path of a record the stale-copies look reads
(`lib/stale_copies.py#read_as`), absolute or relative to the directory the
command runs in. Stdin is read as UTF-8, each `\\r\\n` read as `\\n`: the
old text, one line that is exactly `<<< with >>>`, then the new text. The old
text is everything before that line, less the line end that closes the line
before it, and the new text is everything after it, less one line end where
stdin ends with one. So an empty line just before `<<< with >>>` keeps a
line end at the end of the old text, and an empty line at the end of stdin
keeps one at the end of the new text. An empty new text deletes the old
text. The quoted delimiter `'EOF'` hands every character to stdin as typed.

The old text must stand in the record at exactly one place, overlapping
places counted. Where the record holds `\\r\\n`, each `\\n` of the old and
the new text is matched and written as `\\r\\n`. That one place is
replaced, every other byte stays as it stood, and the record is written
through a file beside it, so it stands whole, as it was or as replaced. Then
the look of `lib/stale_copies.py`, the one the `PostToolUse` hook runs after
an `Edit`, names each place in the item's records that it finds still holding
the words replaced. A copy in other words or beside other words is not looked
for, and the line printed where the look finds no place says so. The places are
for the writer to judge and change no exit code.

Exit 0: the record holds the new text. Exit 1: a refusal, with nothing
written and each cause on its own stderr line: a record the look does not
read, a form of stdin other than the one above, an empty old text, an old
text equal to the new, or an old text that does not stand at one place. Exit
2: a record, a record of the work item or stdin that cannot be read as UTF-8
or written, or arguments argparse refuses, with nothing written. The command
writes no other file, stages nothing and makes no commit.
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
LOOK = sibling.load("lib/stale_copies.py")
OPEN_ROW = sibling.load("skills/implement/scripts/open_row.py")

# The line of stdin that stands between the old text and the new.
WITH = "<<< with >>>"

SAYS = "agentic replace: {why}"
CANNOT_READ = "agentic replace: {path} could not be read ({why})"
CANNOT_WRITE = "agentic replace: {path} could not be written ({why})"
NOT_A_RECORD = "{path} is no record the look reads: {why}"
NO_WITH = "stdin holds no line that is exactly `" + WITH + "`"
MANY_WITH = "stdin holds {times} lines that are exactly `" + WITH + "`"
NO_OLD = "the old text is empty"
SAME = "the old text and the new text are the same"
NOT_ONCE = "the old text stands at {times} places in `{rel}`, and not at one"
WROTE = "agentic replace: replaced one text in `{rel}` of work item {item}"
NAMING = (
    "agentic replace: words this replacement took out of `{rel}` still stand in "
    "the records of work item {item}, outside `trail/` and `inspection.md`:"
)
NONE = (
    "agentic replace: the look found no place in the records of the work item "
    "outside `trail/` and `inspection.md` that holds the replaced words with the "
    "words beside them; a copy in other words or beside other words is not "
    "looked for"
)


def split(text):
    """`(old, new, why)` of stdin's TEXT, its line ends `\\n`: the two texts
    on each side of the line `WITH`, or why there are none."""
    lines = text.split("\n")
    at = [n for n, line in enumerate(lines) if line == WITH]
    if not at:
        return None, None, NO_WITH
    if len(at) > 1:
        return None, None, MANY_WITH.format(times=len(at))
    old = "\n".join(lines[: at[0]])
    new = "\n".join(lines[at[0] + 1 :])
    new = new.removesuffix("\n")
    if not old:
        return None, None, NO_OLD
    if old == new:
        return None, None, SAME
    return old, new, ""


def standing(text, old):
    """The index of each place in TEXT where OLD stands, overlapping places
    among them."""
    found = []
    at = text.find(old)
    while at != -1:
        found.append(at)
        at = text.find(old, at + 1)
    return found


def read(path):
    """The text of the file at PATH, its line ends as they stand. Raises
    OSError or UnicodeError."""
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


def refuse(causes):
    """Say each of CAUSES on stderr. Returns the exit code of a refusal."""
    for why in causes:
        print(SAYS.format(why=why), file=sys.stderr)
    return 1


def parser():
    """The argument parser."""
    parser = argparse.ArgumentParser(
        prog="agentic replace",
        description="Replace one exact text in a work item's record, and name "
        "each place the stale-copies look finds in the item's records still "
        "holding the words it replaced. Stdin holds the old text, a line `"
        + WITH
        + "`, then the "
        "new text. Refuses, and writes nothing, where the old text does not "
        "stand in the record at one place, or the file is no record the look "
        "reads.",
    )
    parser.add_argument("record", help="the record's path")
    return parser


def main(argv=None, stdin=None):
    """The command, reading the two texts from the binary stream STDIN.
    Returns the exit code."""
    args = parser().parse_args(sys.argv[1:] if argv is None else list(argv))
    try:
        said = (stdin or sys.stdin.buffer).read().decode("utf-8")
    except (OSError, UnicodeError) as exc:
        print(CANNOT_READ.format(path="stdin", why=exc), file=sys.stderr)
        return 2

    causes = []
    path = os.path.abspath(args.record)
    located, why = LOOK.read_as(path)
    if located is None:
        causes.append(NOT_A_RECORD.format(path=args.record, why=why))
    old, new, why = split(said.replace("\r\n", "\n"))
    if why:
        causes.append(why)
    if causes:
        return refuse(causes)
    item, rel = located

    try:
        text = read(path)
    except (OSError, UnicodeError) as exc:
        print(CANNOT_READ.format(path=path, why=exc), file=sys.stderr)
        return 2
    written_old, written_new = old, new
    if "\r\n" in text:
        written_old, written_new = (t.replace("\n", "\r\n") for t in (old, new))
    places = standing(text, written_old)
    if len(places) != 1:
        return refuse([NOT_ONCE.format(times=len(places), rel=rel)])

    # The look reads each record after the write, so one it cannot read is
    # found before the write: a look that failed then would read as a look
    # that found nothing.
    for other in LOOK.records(item):
        at = os.path.join(item, *other.split("/"))
        try:
            read(at)
        except (OSError, UnicodeError) as exc:
            print(CANNOT_READ.format(path=at, why=exc), file=sys.stderr)
            return 2

    start = places[0]
    replaced = text[:start] + written_new + text[start + len(written_old) :]
    try:
        OPEN_ROW._replace(path, replaced)
    except OSError as exc:
        print(CANNOT_WRITE.format(path=path, why=exc), file=sys.stderr)
        return 2

    name = os.path.basename(item)
    print(WROTE.format(rel=rel, item=name))
    holding = LOOK.places(item, rel, old, new)
    if holding:
        print(LOOK.context(NAMING.format(rel=rel, item=name), holding))
    else:
        print(NONE)
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
