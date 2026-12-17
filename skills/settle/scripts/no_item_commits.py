#!/usr/bin/env python3
"""no_item_commits — the commits of a range that add no work item.

`settle.py` loads this module through `lib/sibling.py` for the section of its
dry run that lists the released commits no work item's directory holds. A
route the settling session judges (`skills/settle/SKILL.md` step 5) can be a
commit that belongs to no work item, and a squash merge writes its own
message, so the trailer a branch commit carried is not there to find. What
stays in a squash commit is its diff, and this module reads that.

`listing` answers one question: which commits of a range on a ref add no file
under `<name>/threads/<id>/`, `<name>` one directory at the repository's top
of any name, and carry no routing trailer that names a work item. A merge
commit is not read, since it shows no diff of its own. The three trailer keys
are `IADD-Routing`, `AICD-Routing`, which the pull request's check reads
beside it, and `Seal-Routing`, which a commit of an older build carries, and
git's own trailer parser reads them, so the key matches as git matches it. A
trailer whose value is `no work item` does not name one: its commit is listed,
with the trailer, and a commit carrying one trailer that names a work item and
one that reads `no work item` is not listed.

The range opens at the commit the caller names, normally the newest commit
that removed a plan (`settle.py#removing_commits`). Where the caller names
none, it opens after the oldest commit that adds a file under a work item's
directory, so a repository's first settle does not list each commit made
before it adopted the plugin, and a ref with no such commit lists none.

The module starts no `git` of its own: its caller hands it the runner that
returns a command's standard output as text and raises `RuntimeError`, saying
what `git` said, where it fails (`settle.py#git_out`).
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "lib"))
import sibling  # noqa: E402

# The directory name `lib/optin.py` gives the work items under a root.
_WORK_ITEMS = sibling.load("lib/optin.py").WORK_ITEMS

# A path of a file inside a work item's directory under a records root of any
# name, `<id>` being `<unix-epoch-seconds>-<slug>` (`skills/implement/SKILL.md`),
# so a project's own `src/threads/pool/` is no work item; a directory of the
# project named like an id still is one. A path with a newline in it is read
# the same way.
ITEM_FILE_RE = re.compile(rf"[^/]+/{re.escape(_WORK_ITEMS)}/[0-9]+-[^/]+/.+", re.DOTALL)
# The trailer keys, and the value that names no work item.
KEYS = ("IADD-Routing", "AICD-Routing", "Seal-Routing")
NO_WORK_ITEM = "no work item"
# What the log prints for each commit: U+0001, the full hash, the short hash,
# the commit date, the trailers of KEYS joined by U+001E, and the subject,
# the last three apart by U+001F. The header is read whole, so that a path
# that opens with U+0001 is not read as a commit.
FORMAT = (
    "--format=%x01%H %h %cs%x1f%(trailers:"
    + ",".join(f"key={k}" for k in KEYS)
    + ",unfold,separator=%x1e)%x1f%s"
)
HEADER_RE = re.compile(r"\x01([0-9a-f]{40,64}) ([0-9a-f]+) (.*)", re.DOTALL)


def log_of(git_out, root, revisions):
    """`[(header, [path])]` for each commit `git log` of REVISIONS in the
    repository at ROOT prints, newest first, HEADER being the fields of
    `FORMAT` after U+0001 and each path one the commit adds. Merges are left
    out, renames are off so each field is one path, and `-z` quotes none. A
    commit that adds nothing is listed with no path: the log is asked with
    `--name-status` and no `--diff-filter`, because a filter drops from the
    log each commit it leaves no change of, and those are the commits this
    module lists. After a header the fields are a status and a path, in
    turn, and a field in a path's place is a path whatever it opens with."""
    listed = git_out(
        root,
        "log",
        "-z",
        "--no-merges",
        "--no-renames",
        "--name-status",
        FORMAT,
        revisions,
    )
    commits, status = [], None
    for field in listed.split("\0"):
        if status is not None:
            if status == "A":
                commits[-1][1].append(field)
            status = None
            continue
        field = field.lstrip("\n")
        header = HEADER_RE.match(field)
        if header:
            commits.append((header.groups(), []))
        elif field and commits:
            status = field
    return commits


def adds_an_item_file(paths):
    """Whether any of PATHS is a file inside a work item's directory."""
    return any(ITEM_FILE_RE.fullmatch(path) for path in paths)


def first_adding(git_out, root, ref):
    """`(hash, short hash)` of the commit of REF that `git log` lists last
    among those adding a file inside a work item's directory, or None where
    no commit does. Raises `RuntimeError`, saying what `git` said, where it
    fails."""
    found = None
    for (full, short, _rest), paths in log_of(git_out, root, ref):
        if adds_an_item_file(paths):
            found = (full, short)
    return found


def carried(trailers):
    """What the commit's TRAILERS, git's lines `Key: value` joined by
    U+001E, say of its route: None where one names a work item, the line
    that reads `no work item` where every trailer does, and "" where it
    carries none."""
    lines = [t.strip() for t in trailers.split("\x1e") if t.strip()]
    values = [line.partition(":")[2].strip() for line in lines]
    if any(value != NO_WORK_ITEM for value in values):
        return None
    return lines[0] if lines else ""


def listing(root, ref, since, git_out):
    """`(start, listed)` for the commits of REF in the repository at ROOT
    after SINCE, the full hash of a commit, or where SINCE is None after the
    oldest commit that adds a file inside a work item's directory.

      start   `(hash, short hash)` of that oldest commit where SINCE is
              None; None where SINCE is given, and where SINCE is None and
              no commit adds such a file, in which case none is listed
      listed  `[(short hash, commit date, subject, trailer)]`, newest first,
              for each commit that adds no file inside a work item's
              directory and carries no routing trailer naming a work item;
              `trailer` is the line `IADD-Routing: no work item`, or the
              line under another key of KEYS, as the commit carries it, or
              "" where it carries none

    GIT_OUT is the runner of the module's docstring. Raises `RuntimeError`,
    saying what `git` said, where it fails."""
    start = None
    if since is None:
        start = first_adding(git_out, root, ref)
        if start is None:
            return None, []
        since = start[0]
    listed = []
    for (_full, short, rest), paths in log_of(git_out, root, f"{since}..{ref}"):
        date, trailers, subject = rest.split("\x1f", 2)
        said = carried(trailers)
        if said is None or adds_an_item_file(paths):
            continue
        listed.append((short, date, subject, said))
    return start, listed
