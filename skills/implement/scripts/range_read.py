#!/usr/bin/env python3
"""agentic range: the read a builder makes of its range and of the work item's
records before it closes a phase or a fix pass, printed into one file.

  agentic range <item> --from <commit> --out <file> [--fix-pass]

`<item>` is the work item's directory, `--from` the commit the range starts
after, and `--out` the file the command writes, replacing what it held.
`--fix-pass` takes no value: it is the read of a fix pass, and changes only
which records print whole (below).

The file opens with the line `RANGE_LINE`, both commits as full hashes, and
the line `BOUND_LINE`, which names the bound below. Then comes each path
`git diff <from> <HEAD>` changes, in git's order, under a line naming it:

- a `.md` path, each hunk with every line of HEAD's file from the blank
  line, or the file's start, before the hunk's first changed line to the
  blank line, or the file's end, after its last, up to the bound
  (`PROSE_HEAD`). git's function context reaches a code unit and stops
  short of a prose paragraph, and no `git diff` flag stops a hunk at blank
  lines, so the command reads the hunks `-U0` prints and HEAD's text and
  draws the paragraph itself. Hunks whose spans meet print as one, and
  each printed hunk carries a header in git's form with no function line
  after it;
- a keep file of the work item, `frame/keep-<N>.txt` or
  `frame/keep-<N>-paths.txt` under its directory (`lib/optin.py#KEEP`),
  each hunk as `git diff -U0` prints it, its header with no function line
  after it, and no line around it (`KEEP_HEAD`). A keep file holds no
  blank line, so its paragraph is the whole file, and each of its lines is
  read alone, by its kind. A keep file the range adds prints whole, since
  each of its lines is new. Another work item's keep file is another text
  path, and where the root is local no keep file is in the range;
- every other text path as `git diff -W` prints it, each hunk widened on
  either side to that same blank line wherever `-W` stopped short of it,
  up to the bound (`WHOLE_HEAD`). With no diff driver set, git takes a
  line that opens with a letter, `_` or `$` as a unit's first line, so a
  hunk in a docstring or a comment prints from the nearest such line and
  not from its paragraph's start. A hunk `-W` printed to its paragraph,
  and that the bound did not cut, prints as git printed it; a widened one,
  a cut one, or one joined to another, carries a header in git's form with
  no function line after it;
- a binary path, a deleted path and a path whose entry is a submodule's
  commit on either side of the range named and not printed (`BINARY`,
  `DELETED`, `SUBMODULE`). A submodule's entry holds a commit and no text,
  so the path's text is in the file nowhere, a file put in place of a
  submodule among them: the builder reads that file by hand.

The bound is `BOUND` lines: a hunk's paragraph or unit prints no line
above the line `BOUND` lines before the first of the hunk's own lines, or
below the line `BOUND` lines after its last. A hunk's own lines are the
lines of HEAD it adds or changes, and for a hunk that only deletes, the
line its paragraph is drawn from (below). Every line a hunk adds, changes
or deletes prints, however many there are, so a path the range adds prints
whole. Hunks are joined once cut, where their spans meet. A printed hunk
whose paragraph or unit, or that of a hunk joined into it, reaches past the
bound carries `CUT` after its header's closing `@@`. The cut keeps a short
paragraph or unit whole and needs no file a repository declares: a diff
driver's pattern stands in git's configuration, which no commit carries,
and a function-name pattern the plugin shipped would be a list of
spellings for each language.

Then come the work item's records that state the present, `RECORDS`, in
that order. Without `--fix-pass`, the read of a phase, each prints whole as
HEAD holds it under a line naming its path (`RECORD`). With it, only
`FIX_PASS` print whole, and each other record is named on a line of its own
as not printed whole (`BY_HUNKS`): a hunk the range holds in it still prints
above, with the other paths. A record to print whole that HEAD does not
hold is named as absent (`ABSENT`). No line is shortened or wrapped, and no
record is cut at the bound.

To standard output it prints the range, the file's path with the number of
lines written (`WROTE`), the bytes of the file, of its hunks and of its
records (`SIZE`), the bound with the number of printed hunks it cut
(`CUT_COUNT`), each path it named and did not print (`NOT_PRINTED`,
`ABSENT`), each record it named as not printed whole (`NOT_WHOLE`), and
each tracked path with an uncommitted change, which it names as not read
(`NOT_READ`): the file holds HEAD's text, and the change on disk is in it
nowhere. The hunks are the file's lines from its third to the line before
the first record's, the records its lines from that one to its end, and
the two lines that open the file are in neither; each is counted in the
bytes the file holds on disk.

It judges nothing. Whether a printed statement is one HEAD contradicts is
the builder's reading of the file, and the next round's.

Edge cases, stated here and held by no other text:

- A line is read as git numbers it, ended by LF alone. A line is blank where
  it holds nothing but spaces, tabs and a carriage return.
- A hunk that only deletes is widened, and cut, from the line of HEAD
  before the deletion, or from the file's first line where the deletion
  opens the file. A path HEAD holds empty prints the hunks `-U0` gives, as
  git prints them, which are the hunks `-W` gives too.
- A `-U0` hunk that no `-W` hunk holds, where the two prints place a change
  differently, is widened to its paragraph alone, up to the bound.
- A rename is read as git reads one with `--no-renames`: the old path
  deleted and the new one added, which prints whole.
- In local mode the records stand under the common git directory, which no
  commit holds, so each record the file prints whole is read on disk and
  its line says so (`ON_DISK`, `ABSENT_ON_DISK`); the range itself is still
  read from git.
  A record read on disk is decoded by `lib/gitcmd.py#decoded`, so its
  lines end in LF alone where the disk holds CRLF, as a record read from
  git does.
- Each git command is built by `lib/gitcmd.py#argv`, a pathspec is read
  literally, each path is taken from `-z` output, and an external diff, a
  textconv filter, colour and an `ignore` setting for submodules are
  switched off, and so is git's joining of nearby hunks in the `-U0`
  prints and in the `-W` print. So neither a configuration nor a
  `.gitmodules` entry can take a path out of what the command prints or
  reads. It writes nothing but `--out`, reads no transcript and reaches no
  network.

Exit: 0 the file is written. 2 nothing is written: an argument is missing,
the git that answers is older than `lib/gitcmd.py#OLDEST`, `<item>` is not
a directory directly under the work items of a marked root, `--from` does
not resolve to a commit or is not an ancestor of HEAD, a git command did
not answer or exited non-zero, or the file could not be written; the line
on stderr names which. It has no other exit, because it judges nothing.
"""

import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "lib")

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
gitcmd = sibling.load("lib/gitcmd.py")
optin = sibling.load("lib/optin.py")
routing = sibling.load("lib/routing.py")

# The records of a work item that state the present, in the order the file
# prints them.
RECORDS = (
    routing.FILENAME,
    optin.DESIGN,
    optin.PLAN,
    optin.QUESTIONS,
    optin.GAPS,
    optin.CHANGELOG,
)

# The records a fix pass's read prints whole: the two the builder writes. The
# other records of `RECORDS` are read whole after the pass, by the round that
# follows it or, where no round follows it, by the inspector.
FIX_PASS = (optin.GAPS, optin.CHANGELOG)

# The paths printed a paragraph at a time, with no unit `git diff -W` gives.
PROSE = ".md"

# The mode git gives a submodule's entry, which holds a commit and no text.
GITLINK = "160000"

# Every pathspec is a path, never a pattern.
LITERAL = {"GIT_LITERAL_PATHSPECS": "1"}

# The options of every `git diff` the command runs.
DIFF = ("diff", "--no-color", "--no-ext-diff", "--no-textconv", "--no-renames")

# A hunk header as `git diff` prints it, the function line after it unread.
HUNK = re.compile(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")

# The number of lines a hunk's paragraph or unit prints on either side of the
# hunk's own lines, at most. #1705 chose it from a count of the lines each
# bound printed over two repositories' histories, and `BOUND_LINE` names it
# in the file.
BOUND = 40

RANGE_LINE = "range: {start}..{head}"
BOUND_LINE = (
    "bound: {bound} lines; no hunk prints a line of its paragraph or unit "
    "further than {bound} lines from its own lines on either side"
)
# After the closing `@@` of a printed hunk the bound cut.
CUT = " [cut at the bound]"
PROSE_HEAD = "==> {path}: each hunk with its paragraph at HEAD, up to the bound <=="
KEEP_HEAD = "==> {path}: keep file, each hunk at its own lines <=="
WHOLE_HEAD = (
    "==> {path}: each hunk with its unit, as git diff -W gives it, and its "
    "paragraph at HEAD, up to the bound <=="
)
BINARY = "==> {path}: binary, not printed <=="
SUBMODULE = "==> {path}: submodule, not printed <=="
DELETED = "==> {path}: deleted, not printed <=="
RECORD = "==> {path}: whole at HEAD <=="
ABSENT = "==> {path}: not at HEAD <=="
ON_DISK = "==> {path}: whole on disk, since the root is local <=="
ABSENT_ON_DISK = "==> {path}: not on disk, since the root is local <=="
BY_HUNKS = "==> {path}: not printed whole, since --fix-pass prints it by its hunks <=="

SUMMARY = "agentic range: {start}..{head}"
WROTE = "wrote: {out}, {lines} lines"
SIZE = "bytes: {total} in the file, {hunks} in its hunks, {records} in its records"
CUT_COUNT = "bound: {bound} lines, printed hunks cut at it: {cut}"
NOT_PRINTED = "not printed: {path}, {why}"
NOT_WHOLE = "not printed whole: {path}, since --fix-pass prints it by its hunks"
NOT_READ = "not read: {path} has an uncommitted change, which the file does not hold"


class Refused(Exception):
    """An input the command cannot read a range from; its one line names
    why."""


def _git(root, *args):
    """What git printed for ARGS in ROOT, a pathspec read literally;
    `lib/gitcmd.py#Exited` for a non-zero exit."""
    return gitcmd.git(root, *args, env=LITERAL, check=True).stdout


def _fields(out):
    """The NUL-ended fields of OUT, git's `-z` output."""
    return [field for field in out.split("\0") if field]


def _lines(text):
    """TEXT's lines as git numbers them, ended by LF alone, with no empty
    line after a final LF."""
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    return lines


def _blank(line):
    return line.strip(" \t\r") == ""


def _work_item(item, cwd):
    """`(root, directory, rel)`: the repository ITEM's range is read in,
    ITEM's real path, and its `/`-joined path in the tree, or None where
    the root is local. `Refused` where ITEM is not a directory directly
    under the work items of a marked root."""
    if not os.path.isdir(item):
        raise Refused(f"{item} is not a directory")
    full = os.path.realpath(item)
    # A local-mode item sits under the common git directory, where git finds
    # no checkout, so its repository is the working directory's.
    root = optin.repo_root(full) or optin.repo_root(cwd)
    home = optin.home_at(root)
    if not home or os.path.dirname(full) != os.path.realpath(
        os.path.join(home, optin.WORK_ITEMS)
    ):
        raise Refused(
            f"{item} is not a work item's directory: one directly under "
            f"`{optin.WORK_ITEMS}/` of a marked records root"
        )
    if not optin.home_name(root):
        return root, full, None
    rel = os.path.relpath(full, os.path.realpath(root))
    return root, full, gitcmd.git_path(rel)


def _commit(root, name):
    """The full hash of the commit NAME resolves to in ROOT; `Refused`
    where it resolves to none."""
    done = gitcmd.git(
        root,
        "rev-parse",
        "--verify",
        "--quiet",
        "--end-of-options",
        f"{name}^{{commit}}",
    )
    if done.returncode:
        raise Refused(f"--from {name} does not resolve to a commit")
    return done.stdout.strip()


def _ancestor(root, start, head):
    """`Refused` where START is not an ancestor of HEAD."""
    done = gitcmd.git(root, "merge-base", "--is-ancestor", start, head)
    if done.returncode == 1:
        raise Refused(f"--from {start} is not an ancestor of HEAD, {head}")
    if done.returncode:
        raise gitcmd.Exited(
            ["git", "merge-base", "--is-ancestor", start, head],
            done.returncode,
            done.stderr,
        )


def _changed(root, start, head):
    """`[(path, status, gitlink)]` of each path the range changes, in git's
    order; GITLINK holds where either side of the path is a submodule's
    commit."""
    fields = _fields(_git(root, *DIFF, "--raw", "-z", start, head))
    changed = []
    # `--raw -z` prints `:<old mode> <new mode> <old> <new> <status>`, then
    # `<path>`, each ended by NUL: one path each, since DIFF holds
    # `--no-renames`.
    for meta, path in zip(fields[0::2], fields[1::2], strict=True):
        old_mode, new_mode, _old, _new, status = meta.lstrip(":").split(" ")
        changed.append((path, status, GITLINK in (old_mode, new_mode)))
    return changed


def _binary(root, start, head):
    """The paths the range changes that git reads as binary."""
    held = set()
    for field in _fields(_git(root, *DIFF, "--numstat", "-z", start, head)):
        added, deleted, path = field.split("\t", 2)
        if added == "-" and deleted == "-":
            held.add(path)
    return held


def _hunks(lines):
    """`(header, hunks)` of LINES, what `git diff` printed for one path: the
    lines before the first hunk, and each hunk as the list
    `[old_start, old_count, new_start, new_count, body, line]`, LINE the
    hunk's header as git printed it."""
    header, hunks = [], []
    for line in lines:
        found = HUNK.match(line)
        if found:
            old, old_count, new, new_count = found.groups()
            hunks.append(
                [
                    int(old),
                    1 if old_count is None else int(old_count),
                    int(new),
                    1 if new_count is None else int(new_count),
                    [],
                    line,
                ]
            )
        elif hunks:
            hunks[-1][4].append(line)
        else:
            header.append(line)
    return header, hunks


def _at(start, count):
    """One side of a hunk header, as git writes it."""
    if count == 0:
        return f"{start - 1},0"
    return str(start) if count == 1 else f"{start},{count}"


def _anchor(hunk):
    """`(first, last)`: the lines of HEAD a `-U0` hunk changes, or for a
    hunk that only deletes, the line of HEAD before the deletion, or the
    file's first line where the deletion opens the file."""
    _old, _old_count, start, length = hunk[:4]
    if length:
        return start, start + length - 1
    return max(start, 1), max(start, 1)


def _paragraph(new, hunk):
    """`(first, last)`: HUNK's lines of NEW, HEAD's lines of the path,
    widened to the blank line, or the file's edge, on either side."""
    first, last = _anchor(hunk)
    while first > 1 and not _blank(new[first - 2]):
        first -= 1
    while last < len(new) and not _blank(new[last]):
        last += 1
    return first, last


def _paragraphs(new, hunks, wide=()):
    """`(lines, cut)`: the lines that print HUNKS, `_hunks`'s of `-U0`,
    against NEW, HEAD's lines of the path, and how many printed hunks the
    bound cut. Each hunk is widened to the blank lines around it, and to the
    hunk of WIDE, `_hunks`'s of `-W`, that holds it, then cut at `BOUND`
    lines from its own lines on either side; hunks whose cut spans meet are
    joined, each joined hunk under a header in git's form. A joined hunk
    that spans one hunk of WIDE exactly, and that the bound did not cut,
    prints as git printed that hunk; one the bound cut carries `CUT` after
    its header."""
    spans = []
    for hunk in hunks:
        first, last = _paragraph(new, hunk)
        at, end = _anchor(hunk)
        for _o, _oc, start, length, _b, _line in wide:
            if start <= at <= start + length - 1:
                first, last = min(first, start), max(last, start + length - 1)
        low, high = max(first, at - BOUND), min(last, end + BOUND)
        if spans and low <= spans[-1][1] + 1:
            spans[-1][1] = max(spans[-1][1], high)
            spans[-1][2].append(hunk)
            spans[-1][3].append((first, last))
        else:
            spans.append([low, high, [hunk], [(first, last)]])
    kept = {(hunk[2], hunk[2] + hunk[3] - 1): hunk for hunk in wide}
    printed, moved, cuts = [], 0, 0
    for first, last, held, widened in spans:
        grown = sum(length - old_count for _o, old_count, _s, length, *_ in held)
        cut = any(start < first or end > last for start, end in widened)
        cuts += cut
        if (first, last) in kept and not cut:
            _o, _oc, _s, _n, body, line = kept[(first, last)]
            printed += [line, *body]
            moved += grown
            continue
        size = last - first + 1
        mark = CUT if cut else ""
        printed.append(
            f"@@ -{_at(first - moved, size - grown)} +{_at(first, size)} @@{mark}"
        )
        at = first
        for _old, _old_count, start, length, body, *_ in held:
            upto = start - 1 if length else start
            printed += [" " + line for line in new[at - 1 : upto]]
            printed += body
            at = start + length if length else start + 1
        printed += [" " + line for line in new[at - 1 : last]]
        moved += grown
    return printed, cuts


def _prose(root, start, head, path, unit=False):
    """`(lines, cut)`: the lines that print PATH's hunks, each with its
    paragraph at HEAD, and where UNIT holds, with the unit `git diff -W`
    gives it too, up to `BOUND`; and how many printed hunks the bound
    cut."""
    printed = _lines(
        _git(root, *DIFF, "-U0", "--inter-hunk-context=0", start, head, "--", path)
    )
    new = _lines(_git(root, "cat-file", "blob", f"{head}:{path}"))
    if not new:
        return printed, 0
    header, hunks = _hunks(printed)
    units = ()
    if unit:
        whole = _lines(
            _git(root, *DIFF, "-W", "--inter-hunk-context=0", start, head, "--", path)
        )
        units = _hunks(whole)[1]
    lines, cut = _paragraphs(new, hunks, units)
    return header + lines, cut


def _keep(path, rel):
    """Whether PATH is a keep file of the work item at REL, its `/`-joined
    path in the tree; never where REL is None, since a local root's records
    stand outside the tree."""
    if rel is None or not path.startswith(rel + "/"):
        return False
    return optin.KEEP.fullmatch(path[len(rel) + 1 :]) is not None


def _own_lines(root, start, head, path):
    """The lines `git diff -U0` prints for PATH, each hunk unwidened and its
    header without the function line git puts after it, since that line is
    one the range did not change."""
    printed = _lines(
        _git(root, *DIFF, "-U0", "--inter-hunk-context=0", start, head, "--", path)
    )
    return [found.group(0) if (found := HUNK.match(line)) else line for line in printed]


def _records(root, head, item, rel, whole=RECORDS):
    """`(lines, absent, by_hunks)`: the lines that print each of the work
    item's records in WHOLE whole and name each other one as not printed
    whole, the path of each record in WHOLE not there, and the path of each
    record not in WHOLE."""
    lines, absent, by_hunks = [], [], []
    if rel is None:
        for name in RECORDS:
            path = os.path.join(item, *name.split("/"))
            shown = gitcmd.git_path(os.path.relpath(path, root))
            if name not in whole:
                lines.append(BY_HUNKS.format(path=shown))
                by_hunks.append(shown)
                continue
            try:
                with open(path, "rb") as f:
                    text = gitcmd.decoded(f.read())
            except FileNotFoundError:
                lines.append(ABSENT_ON_DISK.format(path=shown))
                absent.append(shown)
                continue
            lines += [ON_DISK.format(path=shown), *_lines(text)]
        return lines, absent, by_hunks
    paths = [f"{rel}/{name}" for name in RECORDS]
    held = set(
        _fields(_git(root, "ls-tree", "-r", "-z", "--name-only", head, "--", *paths))
    )
    for name, path in zip(RECORDS, paths, strict=True):
        if name not in whole:
            lines.append(BY_HUNKS.format(path=path))
            by_hunks.append(path)
            continue
        if path not in held:
            lines.append(ABSENT.format(path=path))
            absent.append(path)
            continue
        text = _git(root, "cat-file", "blob", f"{head}:{path}")
        lines += [RECORD.format(path=path), *_lines(text)]
    return lines, absent, by_hunks


def _uncommitted(root):
    """Each tracked path in ROOT with a change no commit holds, staged or
    not."""
    out = _git(
        root, "status", "--porcelain=v1", "-z", "--no-renames", "--untracked-files=no"
    )
    return [field[3:] for field in _fields(out)]


def _text(lines):
    """LINES as the file holds them, each ended by LF."""
    return "".join(line + "\n" for line in lines)


def _read(item, start, cwd, fix_pass=False):
    """`(parts, summary)`: the file's text as its three parts, the two lines
    that open it, its hunks and its records, and the summary's lines but the
    two `WROTE` and `SIZE` give, which `main` prints second and third once
    the file is written, for the range from START to HEAD and the work item
    ITEM, read from CWD, the records `FIX_PASS` alone whole where FIX_PASS
    holds. `Refused` or `lib/gitcmd.py#Failed` where no file can be
    written.

    The git that answers is asked its version before any other command,
    since `_commit` passes `rev-parse` an option `lib/gitcmd.py#OLDEST`
    gives the version of."""
    old = gitcmd.older(cwd)
    if old:
        raise Refused(old)
    root, full, rel = _work_item(item, cwd)
    head = _commit(root, "HEAD")
    start = _commit(root, start)
    _ancestor(root, start, head)
    opening = [
        RANGE_LINE.format(start=start, head=head),
        BOUND_LINE.format(bound=BOUND),
    ]
    lines, summary, cuts = [], [], 0
    binary = _binary(root, start, head)
    for path, status, gitlink in _changed(root, start, head):
        if status == "D":
            lines.append(DELETED.format(path=path))
            summary.append(NOT_PRINTED.format(path=path, why="deleted"))
        elif gitlink:
            lines.append(SUBMODULE.format(path=path))
            summary.append(NOT_PRINTED.format(path=path, why="submodule"))
        elif path in binary:
            lines.append(BINARY.format(path=path))
            summary.append(NOT_PRINTED.format(path=path, why="binary"))
        elif _keep(path, rel):
            lines += [KEEP_HEAD.format(path=path), *_own_lines(root, start, head, path)]
        else:
            prose = path.endswith(PROSE)
            printed, cut = _prose(root, start, head, path, unit=not prose)
            lines += [(PROSE_HEAD if prose else WHOLE_HEAD).format(path=path), *printed]
            cuts += cut
    whole = FIX_PASS if fix_pass else RECORDS
    records, absent, by_hunks = _records(root, head, full, rel, whole)
    summary += [NOT_PRINTED.format(path=path, why="absent") for path in absent]
    summary += [NOT_WHOLE.format(path=path) for path in by_hunks]
    summary += [NOT_READ.format(path=path) for path in _uncommitted(root)]
    return (_text(opening), _text(lines), _text(records)), [
        SUMMARY.format(start=start, head=head),
        CUT_COUNT.format(bound=BOUND, cut=cuts),
        *summary,
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="agentic range",
        description="Print into one file every hunk of a range with its "
        f"paragraph and its unit, up to {BOUND} lines on either side of the "
        "hunk's own lines, then the work item's records that state the "
        "present, whole, or with --fix-pass gaps.md and changelog.md alone.",
    )
    parser.add_argument("item", help="the work item's directory")
    parser.add_argument(
        "--from",
        dest="start",
        required=True,
        metavar="COMMIT",
        help="the commit the range starts after",
    )
    parser.add_argument(
        "--out", required=True, metavar="FILE", help="the file to write, replaced"
    )
    parser.add_argument(
        "--fix-pass",
        action="store_true",
        help="the read of a fix pass: print gaps.md and changelog.md whole, and "
        "routing.md and the frame files by their hunks alone",
    )
    args = parser.parse_args(argv)
    try:
        parts, summary = _read(args.item, args.start, os.getcwd(), args.fix_pass)
    except Refused as refused:
        print(f"agentic range: {refused}", file=sys.stderr)
        return 2
    except gitcmd.Failed as failed:
        print(f"agentic range: {failed.line}", file=sys.stderr)
        return 2
    text = "".join(parts)
    _opening, hunks, records = (len(part.encode("utf-8")) for part in parts)
    try:
        with open(args.out, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
    except OSError as exc:
        print(
            f"agentic range: {args.out} could not be written ({exc})", file=sys.stderr
        )
        return 2
    print(summary[0])
    print(WROTE.format(out=args.out, lines=text.count("\n")))
    print(SIZE.format(total=len(text.encode("utf-8")), hunks=hunks, records=records))
    for line in summary[1:]:
        print(line)
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
