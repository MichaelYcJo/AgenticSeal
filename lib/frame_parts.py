"""Which parts of a work item's frame files a commit changed, read from git.

`agentic path` draws a step `frame changed` for each commit after the first
that changed a work item's `frame/design.md` or `frame/grounding.md`
(`skills/code-review/scripts/run_path.py`), and the step says what the
commit changed in the frame in place of its subject, which tells a person
nothing of it (#1852). Nothing in a record says what a fold changed, and
nothing is kept beside the tree to say it: git is asked on each run.

`changed` gives, for each commit, the lines below for each of `FILES`, in
that order, that the commit changed against its first parent. **The file's
line** names the file by its path from the work item's directory, then each
level-2 heading, a line opening `HEADING` outside a fence, under which a
hunk of `git diff-tree -U0` holds a line the commit added, removed or
changed, in the order of the hunks: a line of the parent's side names the
heading the parent held it under, and a line above the file's first such
heading names none. A line that holds nothing but whitespace names no
heading, so a section appended after another's last line names its own
heading alone, though git gives the blank line between them under the
heading above, and a commit that changed blank lines alone gives the
file's path with no heading. A row a commit changed is named by its heading
alone: no line holds a row's id or its words (#1873), since the frame's
files hold the rows.

**Each heading stands in a code span** (`_span`). A heading whose span
`lib/closing.py#misread` reads anything in, the test by which
`skills/code-review/scripts/pr_body.py` refuses a line copied from a record,
or that opens a fence, as one holding a run of backticks can, is left out.
So no line this module gives is one the body refuses, and a branch that is
never rewritten never holds a refusal it cannot repair. The lines hold no
commit's id and no word of the commit's message.

A commit git does not show, and a file of `FILES` the commit changed that
the commit or its parent holds as no UTF-8 text, give no line and the
sentence `NOT_SHOWN`, `NOT_DIFFED` or `NOT_TEXT`. Every git command starts
through `lib/gitcmd.py#git`, and none is one a git older than
`lib/gitcmd.py#OLDEST` refuses.

Standard library only, and Python 3.9 syntax: `pr_body.py` reaches it on
whatever `python3` starts it.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks
import closing
import gitcmd
import lines as markdown
import optin

# The frame files a change names, in the order it names them.
FILES = (optin.DESIGN, optin.GROUNDING, optin.PLAN, optin.QUESTIONS)
# What opens a level-2 heading's line.
HEADING = "## "
# One hunk's header as `git diff-tree -U0` writes it: where the lines start
# on each side and how many there are, one where the count is left out.
HUNK = re.compile(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
NOT_SHOWN = "git does not show the commit"
NOT_DIFFED = "git does not show what the commit changed in `{path}`"
NOT_TEXT = "`{path}` as {held} holds it is no UTF-8 text"
LINE_BREAK = "a path of the work item holds a line break"


def _span(text):
    """TEXT in a code span: a run of backticks one longer than the longest
    run TEXT holds on each side, with a space inside each where TEXT opens
    or ends with a backtick."""
    run = "`" * (max((len(r) for r in re.findall("`+", text)), default=0) + 1)
    pad = " " if text[:1] == "`" or text[-1:] == "`" else ""
    return f"{run}{pad}{text}{pad}{run}"


def _passes(line):
    """Whether LINE is no line the body refuses: `closing.misread` reads
    nothing in it, and it opens no fence."""
    return not any(closing.misread(line)) and not blocks.fence_opener(line)


def _headings(text):
    """For each line of TEXT, as `lib/blocks.py#gfm_lines` splits it, the
    text of the last level-2 heading at or above it outside a fence, or
    None above the first."""
    out, current = [], None
    for line in markdown.readable(text):
        if line.startswith(HEADING):
            current = line[len(HEADING) :].strip()
        out.append(current)
    return out


def _hunks(out):
    """`[(old lines, new lines)]`, each a range of line numbers from 1, for
    each hunk header of OUT, what `git diff-tree -p -U0` printed."""
    found = []
    for line in out.split("\n"):
        head = HUNK.match(line)
        if head:
            old, new = int(head[1]), int(head[3])
            olds = 1 if head[2] is None else int(head[2])
            news = 1 if head[4] is None else int(head[4])
            found.append((range(old, old + olds), range(new, new + news)))
    return found


def _add(found, value):
    """VALUE appended to FOUND where it is no None and FOUND lacks it."""
    if value is not None and value not in found:
        found.append(value)


def _file_lines(name, before, after, hunks):
    """The file's line for the frame file NAME, held as BEFORE by the parent
    and AFTER by the commit, '' where one holds none, over HUNKS, `_hunks`'
    value. A line of a hunk that holds nothing but whitespace names no
    heading."""
    heads = {"old": _headings(before), "new": _headings(after)}
    held = {"old": blocks.gfm_lines(before), "new": blocks.gfm_lines(after)}
    named = []
    for old, new in hunks:
        for side, numbers in (("old", old), ("new", new)):
            for number in numbers:
                if held[side][number - 1].strip():
                    _add(named, heads[side][number - 1])
    spans = [span for span in map(_span, named) if _passes(span)]
    return _span(name) + (": " + ", ".join(spans) if spans else "")


def _changed(top, rel, commit):
    """`(lines, why)` for COMMIT, as `changed` gives each."""
    paths = [f"{rel}/{name}" for name in FILES]
    names = [f"{commit}^{{commit}}"]
    names += [f"{rev}:{path}" for path in paths for rev in (commit, f"{commit}^")]
    if any("\n" in name for name in names):
        return [], LINE_BREAK
    given = "".join(f"{name}\n" for name in names).encode("utf-8")
    try:
        done = gitcmd.git(top, "cat-file", "--batch", given=given, binary=True)
        if done.returncode:
            return [], NOT_SHOWN
        read = gitcmd.batch_blobs(done.stdout, names)
        if read[0][1] != "commit":
            return [], NOT_SHOWN
        out = []
        for k, name in enumerate(FILES):
            after, before = read[1 + 2 * k][0], read[2 + 2 * k][0]
            if after == before:
                continue
            texts = []
            for data, held in ((before, "its parent"), (after, "the commit")):
                try:
                    texts.append("" if data is None else data.decode("utf-8"))
                except UnicodeDecodeError:
                    return [], NOT_TEXT.format(path=name, held=held)
            diff = gitcmd.git(
                top,
                "--literal-pathspecs",
                "diff-tree",
                "-p",
                "-U0",
                "--no-color",
                "--no-ext-diff",
                "--no-textconv",
                f"{commit}^",
                commit,
                "--",
                paths[k],
            )
            if diff.returncode:
                return [], NOT_DIFFED.format(path=name)
            out.append(_file_lines(name, *texts, _hunks(diff.stdout)))
    except gitcmd.Failed as failed:
        return [], " ".join(failed.line.split())
    return out, None


def changed(top, rel, commits):
    """`[(lines, why)]`, one for each of COMMITS, in their order, in the
    checkout whose top is TOP, for the work item whose directory is REL
    from it as git spells paths. LINES are the lines the module docstring
    gives, and WHY is None, or the sentence that says why the commit's
    change was not read, LINES then empty."""
    return [_changed(top, rel, commit) for commit in commits]
