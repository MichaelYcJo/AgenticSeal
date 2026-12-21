#!/usr/bin/env python3
"""agentic close-row: take a run, and close a row of a work item's closing
memo on it, so that no closed row's second cell names a command that did not
run or a commit nobody read.

  agentic close-row <item> --row <text> [--scratch <directory>] -- <command> [<argument> ...]
  agentic close-row <item> --row <text> --record <path> [--words <text>]
  agentic close-row <item> --row <text> --taken-at <commit> [--scratch <directory>] [--words <text>] -- <command> [<argument> ...]

`<item>` is the work item's directory, and the memo is its `gaps.md`, read
through `lib/gaps.py#check_text`, the reader of `agentic unverified`, of
`agentic settle` and of the records arm. `<text>` is text the Item cell of
exactly one open row of the memo's `## Not verified` holds, as that reader
gives the cell. The words after `--` are run as one command with no shell,
from the caller's working directory, with its environment and its standard
streams, and with no limit of time.

**Before the run** the command reads, and refuses where any of these holds,
each cause on its own stderr line: no open row or more than one holds
`<text>`; the memo's reader refuses the memo; `git status --porcelain`
names a path outside the work item's directory, so the run would read a
tree no commit holds; git names no repository or no commit at HEAD; the
working directory stands outside both the repository and the directory
`--scratch` names; the working directory stands in a git work tree other
than the work item's checkout, as a clone under `--scratch` does, of
whatever repository, whose HEAD names no commit or another commit than the
checkout's HEAD, whose tree holds a change, or of which git gives no
status, so the cell would name a commit whose tree the run did not read;
the command's text holds a backtick or a line break, which a cell cannot
hold (`lib/closed_row.py#ran`); the new row names a path of this machine
that `agentic pr-body` refuses in a record (`lib/machine_paths.py`); and
the memo's reader does not return the new row as written. The command is
not run where any refuses. The repository is the one that holds the work
item's directory in its tree; where none does, and the work item stands
under the common git directory of the repository the caller stands in, as
one of a records root in local mode does, it is that repository, and every
path `git status` names stands outside the work item's directory.

**The row.** The Item cell is `closed `, then the item as it stood. The
second cell is the opening `ran` of `lib/closed_row.py`, with the command's
words joined as a POSIX shell reads them (`shlex.join`) and the commit HEAD
names, written in its first 40 hexadecimal digits, so no later object makes
the name stand for two; then `: exit 0`; and where the working directory is
not the repository's top, `, in ` and that directory in backticks. In the
command's text and in that directory, the repository's top is written
`<root>` and the directory `--scratch` names `<scratch>`, the deeper of the
two where both hold a path, each matched as given and as its real path, and
with each `\\` written `/`. A `|` is written `\\|` in the row, which the
table's reader gives back as `|`. What the run showed of the item is the
writer's, after the colon, by hand.

**After the run** the row closes only where the command exited 0 and HEAD
names the commit it named before, in the checkout and in the other work
tree the run started in, where it started in one; otherwise the memo is
left as it stood, and one line names the exit code, or the two commits. A
row whose first word looks like `closed` and is not it is closed with that
word kept in the item, as every item is. The memo is replaced whole,
through a file beside it, so a run that stops leaves its old text or its
new text. The command makes no commit, and takes no lock: the orchestrator
closes rows once the build has ended.

**The two forms that run nothing** close a row on what the writer already
holds. `--record <path>` writes the row's `closed` mark and the opening
`recorded in `<path>``, `<path>` a record of the work item, from the work
item's directory; it refuses a path that leaves the work item's directory,
names the memo or names no file, as the records arm reads a closed row
(`skills/verify/scripts/gate_records.py#Closings.record`). `--taken-at
<commit>` writes the opening `ran `<command>` at `<commit>`` for a run taken
before, the words after `--` joined and placed as the run form does, and
refuses a `<commit>` that git does not read as one commit that HEAD is or
descends from (`Closings.commit`, which runs `git merge-base --is-ancestor`)
and a command text a cell cannot hold. Neither runs the command. Each takes
`--words <text>` for the words after the colon, which a line break or a blank
refuses, and each refuses what the run form refuses before its run: no open
row or more than one that holds `<text>`, a memo its reader refuses, a work
item no repository holds, a new row that names a path of this machine, and a
memo whose reader does not return the new row as written. The run form
takes no `--words`: what the run showed of the item is written after its
`: exit 0` by hand.

Exit codes: 0 the row closed; 1 a refusal, a failed run among them; 2 a file
that cannot be read or written, a directory that is not one, or arguments
argparse refuses. The memo is unchanged at 1 and at 2.
"""

import argparse
import os
import re
import shlex
import stat
import subprocess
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
GAPS = sibling.load("lib/gaps.py")
CLOSED = sibling.load("lib/closed_row.py")
MACHINE = sibling.load("lib/machine_paths.py")

# What a path of the repository's top and of the scratch directory is
# written as in the cell.
ROOT_MARK = "<root>"
SCRATCH_MARK = "<scratch>"
# The digits of the commit the cell names: the most `lib/closed_row.py`
# reads, and a full SHA-1 name.
DIGITS = 40

NO_ROW = "no open row of `{memo}` holds `{text}` in its Item cell, so no row was closed"
ROWS = (
    "the open rows of `{memo}` at lines {lines} each hold `{text}` in their "
    "Item cell: give text only one of them holds"
)
MEMO = "`{memo}`:{line}: {why}"
NO_TOP = "git names no repository holding the work item ({why})"
# Ends each refusal of the work tree the run starts in, where it is another
# than the checkout: a run that has to stand in such a tree, as one in
# another repository's does, closes through `--taken-at`, which runs no
# command.
BY_HAND = (
    "; a run that has to stand in another repository's tree closes through "
    "`agentic close-row --taken-at <commit>`, which runs nothing, as "
    "`skills/implement/before-the-preflight.md` *Orchestrator: the runs on "
    "the real path* states"
)
NOT_UNDER = (
    "the work item stands under neither the tree nor the common git "
    "directory of the repository the command runs in"
)
NO_HEAD = "git names no commit at HEAD ({why})"
NO_STATUS = "git gave no status of the tree ({why})"
UNCLEAN = (
    "the tree holds changes outside the work item's directory `{rel}`, so "
    "the run would read a tree no commit holds: {paths}; commit them or take "
    "them out first"
)
OUTSIDE = (
    "the working directory stands outside both the repository and the "
    "directory `--scratch` names, so the cell could name it only as a path "
    "of this machine: run from inside one of them"
)
NO_CELL = "{why}, so the row was not closed"
MACHINE_PATH = (
    "the new row would name {what}, which `agentic pr-body` refuses in a "
    "record: name it through `--scratch`, or run from inside the repository"
)
READ_BACK = (
    "the memo's reader does not return the closed row as written, so the "
    "command's text holds what a cell of the table cannot hold{why}"
)
NOT_STARTED = "the command did not start ({why}), so the row stays open"
EXITED = "the command exited {code}, so the row stays open"
MOVED = (
    "HEAD named `{before}` before the run and `{after}` after it, so the run "
    "read no one commit, and the row stays open"
)
HEAD_AFTER = "git named no commit at HEAD after the run ({why}), so the row stays open"
BREAKS = "{what} holds a line break or is blank, which a cell of the memo cannot hold"
CLOSED_AT = "agentic close-row: closed the row at line {line} of {memo}"
SAYS = "agentic close-row: {why}"
CANNOT_READ = "agentic close-row: {path} could not be read ({why})"
CANNOT_WRITE = "agentic close-row: {path} could not be written ({why})"
NOT_A_DIRECTORY = "agentic close-row: {path} is not a directory"


def _read(path):
    """The text of PATH with its line ends kept, or `(None, why)`."""
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return handle.read(), ""
    except (OSError, UnicodeDecodeError) as exc:
        return None, str(exc)


def _git(at, *args):
    """`(stdout, "")` of `git -C AT <args>`, or `(None, why)` where git gave
    no answer or exited non-zero."""
    try:
        done = gitcmd.git(at, *args)
    except gitcmd.Failed as exc:
        return None, exc.line
    if done.returncode:
        said = (done.stderr or "").strip()
        return None, said.split("\n")[0] if said else (
            f"git {args[0]} exited {done.returncode}"
        )
    return done.stdout, ""


def top_of(item):
    """`(top, why)`: the top of the repository holding ITEM, or `(None, why)`."""
    out, why = _git(item, "rev-parse", "--show-toplevel")
    if out is None or not out.strip():
        return None, why or "git printed no top"
    return os.path.normpath(out.strip()), ""


def common_top(item, cwd):
    """`(top, why)`: the top of the repository CWD stands in, where ITEM
    stands under that repository's common git directory, as a work item of
    a records root in local mode does; otherwise `(None, why)`."""
    top, why = top_of(cwd)
    if top is None:
        return None, why
    out, why = _git(cwd, "rev-parse", "--git-common-dir")
    if out is None or not out.strip():
        return None, why or "git printed no common directory"
    common = os.path.realpath(os.path.join(cwd, out.strip()))
    if not gitcmd.inside(os.path.realpath(item), common):
        return None, NOT_UNDER
    return top, ""


def head(top):
    """`(commit, why)`: the commit HEAD names in TOP, or `(None, why)`."""
    out, why = _git(top, "rev-parse", "--verify", "--quiet", "HEAD^{commit}")
    if out is None or not out.strip():
        return None, why or "git printed no commit"
    return out.strip(), ""


def outside(top, rel):
    """`(paths, why)`: each path `git status --porcelain` names in TOP that
    is not under REL, the work item's directory `/`-joined from TOP, or
    every path it names where REL is None, the source of a rename among
    them; or `(None, why)` where git gave none."""
    out, why = _git(top, "status", "--porcelain", "-z", "--untracked-files=all")
    if out is None:
        return None, why
    entries = out.split("\0")
    paths, k = [], 0
    while k < len(entries):
        entry = entries[k]
        k += 1
        if len(entry) < 4:
            continue
        named = [entry[3:]]
        if "R" in entry[:2] or "C" in entry[:2]:
            named.append(entries[k] if k < len(entries) else "")
            k += 1
        paths += [
            p
            for p in named
            if p and (rel is None or not (p == rel or p.startswith(rel + "/")))
        ]
    return paths, ""


def matching(rows, text):
    """The open rows of ROWS, `(line, item, who)`, whose Item cell holds
    TEXT."""
    return [row for row in rows if text in row[1]]


def _spellings(path):
    """The spellings PATH is matched in: as given and as its real path, each
    without a trailing separator and with each `\\` written `/`."""
    found = []
    for one in (path, os.path.realpath(path)):
        one = one.rstrip("/\\") or one
        for spelt in (one, one.replace("\\", "/")):
            if spelt not in found:
                found.append(spelt)
    return found


def placed(text, places):
    """TEXT with each spelling of each path of PLACES, `(path, mark)`,
    written as its mark, the longest spelling first. A spelling is matched
    where the character before it is no letter, digit, `_`, `-`, `.` or `~`
    and the one after it no letter, digit, `_` or `-`, as
    `lib/machine_paths.py#names` reads a path."""
    pairs = [(spelt, mark) for path, mark in places for spelt in _spellings(path)]
    for spelt, mark in sorted(pairs, key=lambda pair: -len(pair[0])):
        pattern = r"(?<![\w.~-])" + re.escape(spelt) + r"(?![\w-])"
        text = re.sub(pattern, lambda _m, mark=mark: mark, text)
    return text


def where(cwd, top, scratch):
    """The working directory CWD as the cell names it: None where it is
    TOP, `<root>` or `<scratch>` with its path below the deeper of TOP and
    SCRATCH that holds it, joined with `/`, and False where neither holds
    it. SCRATCH is None where `--scratch` named none."""
    real = os.path.realpath(cwd)
    bases = [(os.path.realpath(top), ROOT_MARK)]
    if scratch is not None:
        bases.append((os.path.realpath(scratch), SCRATCH_MARK))
    held = [(base, mark) for base, mark in bases if gitcmd.inside(real, base)]
    if not held:
        return False
    base, mark = max(held, key=lambda pair: len(pair[0]))
    rel = os.path.relpath(real, base)
    if rel == os.curdir:
        return None if mark == ROOT_MARK else mark
    return mark + "/" + "/".join(rel.split(os.sep))


def cell(command, commit, at):
    """The second cell of the closed row: the opening `ran` naming COMMAND
    and COMMIT, then `: exit 0`, and `, in ` with AT in backticks where AT
    is not None. ValueError where `lib/closed_row.py#ran` refuses."""
    said = CLOSED.ran(command, commit[:DIGITS]) + ": exit 0"
    return said if at is None else said + f", in `{at}`"


def row_line(item, second):
    """The table line of the closed row whose item is ITEM and whose second
    cell is SECOND, each `|` written `\\|`."""
    escaped = (
        text.replace("|", TABLES.ESCAPED_PIPE)
        for text in (GAPS.CLOSED + " " + item, second)
    )
    return "| " + " | ".join(escaped) + " |"


def closed_text(text, line, new):
    """TEXT with its line LINE, counted from 1, replaced by NEW, with the
    line end that line carried."""
    lines = BLOCKS.gfm_lines(text, keepends=True)
    old = lines[line - 1]
    stripped = old.rstrip("\r\n")
    lines[line - 1] = new + old[len(stripped) :]
    return "".join(lines)


def reads_back(before, after, row, second):
    """None where the memo's reader gives AFTER as BEFORE with the open row
    ROW, `(line, item, who)`, now closed and its second cell SECOND, and
    every other row as it gave it; otherwise the reason, for `READ_BACK`."""
    open_before, closed_before, _errors = GAPS.check_text(before)
    open_after, closed_after, errors = GAPS.check_text(after)
    if errors:
        return "".join(f"; the reader says at line {n}: {why}" for n, why in errors)
    line = row[0]
    now = [entry for entry in closed_after if entry[0] == line]
    if (
        open_after != [entry for entry in open_before if entry != row]
        or [entry for entry in closed_after if entry[0] != line] != closed_before
        or len(now) != 1
        or now[0][2] != second
    ):
        return ""
    return None


def row_refusals(text, memo, row_text):
    """`(refusals, rows)`: one line for each cause TEXT, the memo, gives no one
    row to close on ROW_TEXT, and the open rows that hold ROW_TEXT."""
    refusals = []
    open_rows, _closed, errors = GAPS.check_text(text)
    refusals += [MEMO.format(memo=memo, line=n, why=why) for n, why in errors]
    rows = matching(open_rows, row_text)
    if not errors and not rows:
        refusals.append(NO_ROW.format(memo=memo, text=row_text))
    elif len(rows) > 1:
        lines = ", ".join(str(found[0]) for found in rows)
        refusals.append(ROWS.format(memo=memo, lines=lines, text=row_text))
    return refusals, rows


def holding(item, cwd):
    """`(top, rel, why)`: the top of the repository that holds ITEM in its
    tree, with the work item's directory `/`-joined from it, or, where none
    does, the top of the repository CWD stands in where ITEM stands under its
    common git directory, with no `rel`; `(None, None, why)` otherwise."""
    top, why = top_of(item)
    if top is None:
        top, local = common_top(item, cwd)
        if top is None:
            return None, None, NO_TOP.format(why=f"{why}; {local}")
        return top, None, ""
    rel = "/".join(
        os.path.relpath(os.path.realpath(item), os.path.realpath(top)).split(os.sep)
    )
    return top, rel, ""


def closing(top, text, row, second):
    """`(refusals, after)`: the memo TEXT with the open row ROW closed and its
    second cell SECOND, or the lines that refuse it: a new row that names a
    path of this machine, or that the memo's reader does not return as
    written."""
    new = row_line(row[1], second)
    named, _notes = MACHINE.readings(top)
    found = MACHINE.named_in(new, named)
    if found:
        what = " and ".join(MACHINE.NAMES[kind] for kind in found[0][1])
        return [MACHINE_PATH.format(what=what)], None
    after = closed_text(text, row[0], new)
    why = reads_back(text, after, row, second)
    if why is not None:
        return [READ_BACK.format(why=why)], None
    return [], after


def refusals_unrun(item, memo, text, row_text, scratch, form, cwd):
    """`(refusals, after)` for a form that runs nothing: one line for each
    cause the row is refused for, without the command's name, and where none,
    the memo as it is to be written. FORM is `("record", path, words)` or
    `("taken", commit, command, words)`, WORDS None where `--words` gave
    none."""
    refusals, rows = row_refusals(text, memo, row_text)
    said = form[-1]
    if said is not None and (not said.strip() or "\n" in said or "\r" in said):
        refusals.append(BREAKS.format(what="the words"))
    top, _rel, why = holding(item, cwd)
    if top is None:
        refusals.append(why)
    if refusals:
        return refusals, None
    gate = sibling.load("skills/verify/scripts/gate_records.py")
    resolve = gate.Closings(gate.readers(), top, item)
    if form[0] == "record":
        try:
            second = CLOSED.recorded(form[1])
        except ValueError as exc:
            return [NO_CELL.format(why=exc)], None
        unresolved = resolve.record(form[1])
    else:
        places = [(top, ROOT_MARK)]
        if scratch is not None:
            places.append((scratch, SCRATCH_MARK))
        try:
            second = CLOSED.ran(placed(shlex.join(form[2]), places), form[1])
        except ValueError as exc:
            return [NO_CELL.format(why=exc)], None
        unresolved = resolve.commit(form[1])
    if unresolved:
        return [NO_CELL.format(why=unresolved)], None
    if said is not None:
        second = f"{second}: {said}"
    return closing(top, text, rows[0], second)


def refusals_before(item, memo, text, row_text, scratch, words, cwd):
    """`(refusals, plan)`: one line for each cause the run is refused for
    before it is taken, without the command's name, and where none, PLAN,
    `(top, commit, row, new text, tree)` for the run, TREE being the git
    work tree CWD stands in where it is not TOP's, and None otherwise."""
    refusals, rows = row_refusals(text, memo, row_text)
    top, rel, why = holding(item, cwd)
    if top is None:
        refusals.append(why)
        return refusals, None
    paths, why = outside(top, rel)
    if paths is None:
        refusals.append(NO_STATUS.format(why=why))
    elif paths:
        listed = ", ".join(f"`{p}`" for p in paths)
        refusals.append(UNCLEAN.format(rel=rel or item, paths=listed))
    commit, why = head(top)
    if commit is None:
        refusals.append(NO_HEAD.format(why=why))
    at = where(cwd, top, scratch)
    if at is False:
        refusals.append(OUTSIDE)
    # The git work tree the run starts in, where it is another than the
    # checkout, as a clone under `--scratch` is, whatever repository it
    # belongs to: the cell names the checkout's HEAD, so that tree's HEAD
    # names the same commit and its tree holds no change. `main` reads its
    # HEAD again after the run. A working directory in no work tree reads
    # no commit's tree.
    tree = None
    other, _why = top_of(cwd)
    if other is not None and os.path.realpath(other) != os.path.realpath(top):
        tree = other
        theirs = []
        there, why = head(other)
        dirty, unread = outside(other, None)
        if there is None:
            theirs.append(
                "the work tree the working directory stands in names no "
                f"commit at HEAD ({why}), so the cell would name a commit "
                "whose tree the run did not read"
            )
        elif commit is not None and there != commit:
            theirs.append(
                "the working directory stands in another git work tree, "
                f"whose HEAD names `{there}` while the work item's HEAD names "
                f"`{commit}`, so the cell would name a commit whose tree the "
                f"run did not read: check out `{commit}` there, or run from "
                "the work item's checkout"
            )
        if dirty is None:
            theirs.append(NO_STATUS.format(why=unread))
        elif dirty:
            listed = ", ".join(f"`{p}`" for p in dirty)
            theirs.append(
                "the work tree the working directory stands in holds "
                f"changes: {listed}, so the run would read a tree no commit "
                "holds"
            )
        refusals.extend(line + BY_HAND for line in theirs)
    if refusals:
        return refusals, None
    places = [(top, ROOT_MARK)]
    if scratch is not None:
        places.append((scratch, SCRATCH_MARK))
    row = rows[0]
    try:
        second = cell(placed(shlex.join(words), places), commit, at)
    except ValueError as exc:
        return [NO_CELL.format(why=exc)], None
    refused, after = closing(top, text, row, second)
    if refused:
        return refused, None
    return [], (top, commit, row, after, tree)


def run(words):
    """`(exit code, why)` of WORDS run with no shell, here, with this
    process's environment and streams; `(None, why)` where it did not
    start."""
    try:
        return subprocess.run(words, check=False).returncode, ""
    except OSError as exc:
        return None, str(exc)


def _replace(path, text):
    """Replace the file at PATH with TEXT through a file beside it. Raises
    OSError, leaving PATH as it was."""
    mode = stat.S_IMODE(os.stat(path).st_mode)
    handle, staged = tempfile.mkstemp(
        dir=os.path.dirname(os.path.abspath(path)), prefix=".close-row-", suffix=".tmp"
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


def unrun(args, memo, text):
    """The two forms that run nothing, `--record` and `--taken-at`, over the
    memo at MEMO whose text is TEXT: the exit code."""
    if args.record is not None:
        form = ("record", args.record, args.words)
    else:
        form = ("taken", args.taken_at, args.command, args.words)
    refusals, after = refusals_unrun(
        args.item, memo, text, args.row, args.scratch, form, os.getcwd()
    )
    if refusals:
        for line in refusals:
            print(SAYS.format(why=line), file=sys.stderr)
        return 1
    row = matching(GAPS.check_text(text)[0], args.row)[0]
    try:
        _replace(memo, after)
    except OSError as exc:
        print(CANNOT_WRITE.format(path=memo, why=exc), file=sys.stderr)
        return 2
    print(CLOSED_AT.format(line=row[0], memo=memo))
    return 0


def main(argv=None):
    """The command. Returns the exit code."""
    parser = argparse.ArgumentParser(
        prog="agentic close-row",
        usage="%(prog)s [-h] item --row TEXT [--scratch DIRECTORY] -- command "
        "[argument ...]\n       %(prog)s [-h] item --row TEXT --record PATH "
        "[--words TEXT]\n       %(prog)s [-h] item --row TEXT --taken-at "
        "COMMIT [--scratch DIRECTORY] [--words TEXT] -- command [argument ...]",
        description="Run a command, and where it exits 0 at the commit HEAD "
        "names, close the one open row of a work item's gaps.md that holds "
        "--row's text, writing its `closed` mark and the opening "
        "`ran `<command>` at `<commit>`` from what ran. Refuses, and runs "
        "nothing, where the row, the memo, the tree or the cell would not "
        "hold. --record closes the row on a record of the work item, writing "
        "`recorded in `<path>``, and --taken-at on a run taken before, "
        "writing the opening with the commit it is given; neither runs "
        "anything. Every word after the first -- is the command's.",
    )
    parser.add_argument("item", help="the work item's directory")
    parser.add_argument(
        "--row",
        required=True,
        metavar="TEXT",
        help="text the Item cell of exactly one open row holds",
    )
    parser.add_argument(
        "--scratch",
        metavar="DIRECTORY",
        help="a directory outside the repository the run may start in, "
        "written <scratch> in the cell",
    )
    parser.add_argument(
        "--record",
        metavar="PATH",
        help="close the row on a record of the work item, PATH from the work "
        "item's directory, and run nothing",
    )
    parser.add_argument(
        "--taken-at",
        metavar="COMMIT",
        help="close the row on a run taken before, at COMMIT, naming the "
        "command given after --, and run nothing",
    )
    parser.add_argument(
        "--words",
        metavar="TEXT",
        help="with --record or --taken-at, the writer's own words after the "
        "opening's colon",
    )
    argv = sys.argv[1:] if argv is None else list(argv)
    split = argv.index("--") if "--" in argv else len(argv)
    args = parser.parse_args(argv[:split])
    args.command = argv[split + 1 :]
    if args.record is not None and args.taken_at is not None:
        parser.error("--record and --taken-at are two forms: give one")
    if args.record is not None:
        if args.command:
            parser.error("--record runs nothing: give no command after --")
        if args.scratch is not None:
            parser.error("--scratch belongs to a form that names a command")
    elif not args.command:
        parser.error("give the command to run after --")
    if args.words is not None and args.record is None and args.taken_at is None:
        parser.error("--words belongs to --record and --taken-at")
    for path in (args.item, args.scratch):
        if path is not None and not os.path.isdir(path):
            print(NOT_A_DIRECTORY.format(path=path), file=sys.stderr)
            return 2
    memo = os.path.join(args.item, optin.GAPS)
    text, why = _read(memo)
    if text is None:
        print(CANNOT_READ.format(path=memo, why=why), file=sys.stderr)
        return 2
    if args.record is not None or args.taken_at is not None:
        return unrun(args, memo, text)
    refusals, plan = refusals_before(
        args.item, memo, text, args.row, args.scratch, args.command, os.getcwd()
    )
    if refusals:
        for line in refusals:
            print(SAYS.format(why=line), file=sys.stderr)
        return 1
    top, before, row, after, tree = plan
    code, why = run(args.command)
    if code is None:
        said = NOT_STARTED.format(why=why)
    elif code:
        said = EXITED.format(code=code)
    else:
        now, why = head(top)
        there, there_why = (now, why) if tree is None else head(tree)
        if now is None:
            said = HEAD_AFTER.format(why=why)
        elif now != before:
            said = MOVED.format(before=before, after=now)
        elif there is None:
            said = (
                "git named no commit at HEAD of the work tree the run started "
                f"in after the run ({there_why}), so the row stays open"
            )
        elif there != before:
            said = (
                f"the work tree the run started in named `{before}` at HEAD "
                f"before the run and `{there}` after it, so the run read no "
                "one commit, and the row stays open"
            )
        else:
            said = None
    if said:
        print(SAYS.format(why=said), file=sys.stderr)
        return 1
    try:
        _replace(memo, after)
    except OSError as exc:
        print(CANNOT_WRITE.format(path=memo, why=exc), file=sys.stderr)
        return 2
    print(CLOSED_AT.format(line=row[0], memo=memo))
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
