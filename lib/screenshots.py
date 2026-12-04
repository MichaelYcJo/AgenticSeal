"""The screenshots a work item committed, and the link that shows each in a
pull request body.

A work item's directory may hold a `screenshots/` (`docs/layout/the-record-layout.md`
*agentory/threads/<work-item-id>/*). `links` lists every file git carries
there at HEAD, in the work item's own checkout, and writes one line for
each:

    - ![<path under screenshots/>](../blob/<commit>/<path>?raw=true)

`<path>` is the file's path from the repository's top and `<commit>` the
commit `git log -1 --format=%H HEAD -- <path>` names, under git's default
history simplification: the commit that last changed the file on the
branch. Each path and each alt text is percent-encoded by `encoded`, so no
name puts a bracket, a `#`, a `<` or a space on the line. `agentic pr-body`
writes the lines (`skills/code-review/scripts/pr_body.py`), and the pull
request's check, which composes the body again, refuses a body that lacks
one, so no party counts them.

The listing and the commit are read from git and from nothing a person
writes. Where git cannot list HEAD in the work item's checkout, in local
mode, outside a repository and before the first commit, `links` gives no
line and, where a `screenshots/` stands in the work item's directory on
disk, a sentence that says so; it refuses nothing. A file on disk that HEAD
does not carry is no file of the listing, and nothing names it.

Standard library only, and Python 3.9 syntax: `pr_body.py` reaches it on
whatever `python3` starts it.
"""

import os
import sys
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gitcmd
import optin

# The directory of a work item that holds its screenshots.
DIR = "screenshots"
# What stays as it is in a path: the ASCII letters and digits, which
# `urllib.parse.quote` never writes as an escape, and these.
SAFE = "-._~/"
# One link, `{alt}` and `{path}` encoded, `{commit}` its full object id.
LINK = "- ![{alt}](../blob/{commit}/{path}?raw=true)"
NOT_LISTED = (
    "git does not list HEAD in the checkout this reads for the work item's "
    f"`{DIR}/`, so the body links none of its files"
)
NO_COMMIT = (
    "git names no commit for `{path}` in the work item's `" + DIR + "/`, so the "
    "body links none of its files"
)


def encoded(text):
    """TEXT with each byte of its UTF-8 encoding that is not an ASCII letter,
    a digit or one of `SAFE` written as `%` and two uppercase hexadecimal
    digits. A name git gave that is not UTF-8 holds its bytes, as
    `os.fsdecode` reads them on a POSIX system."""
    return urllib.parse.quote_from_bytes(os.fsencode(text), safe=SAFE)


def _top(item, root):
    """The work item's directory from the repository's top, `/`-joined, or
    None where it is not in ROOT's tree: ROOT empty, the item in no checkout
    of it, or under the git directory, where local mode keeps it and no
    commit holds it."""
    if not root:
        return None
    top, here = os.path.realpath(root), os.path.realpath(item)
    if not gitcmd.inside(here, top):
        return None
    common = optin.git_common_dir(root)
    if common and gitcmd.inside(here, os.path.realpath(common)):
        return None
    rel = gitcmd.git_path(os.path.relpath(here, top))
    return None if rel == "." else rel


def listed(item, root):
    """`(paths, why)`: each blob `git ls-tree -r HEAD` lists under the work
    item's `screenshots/`, ITEM, run in ROOT, the repository's checkout, at
    any depth, as its path from the repository's top in the order git lists
    them; a regular file, an executable and a symbolic link are blobs.

    PATHS is empty and WHY `NOT_LISTED` where git cannot list HEAD there
    and a `screenshots/` stands in ITEM on disk; WHY is None where it
    stands nowhere or git listed HEAD."""
    shots = os.path.join(item, DIR)
    top = _top(item, root)
    out = None
    if top is not None:
        try:
            done = gitcmd.git(
                root, "ls-tree", "-r", "-z", "HEAD", "--", f"{top}/{DIR}/", binary=True
            )
        except gitcmd.Failed:
            done = None
        if done is not None and done.returncode == 0:
            out = done.stdout
    if out is None:
        return [], (NOT_LISTED if os.path.isdir(shots) else None)
    paths = []
    for entry in out.split(b"\0"):
        meta, _tab, path = entry.partition(b"\t")
        if meta.split()[1:2] == [b"blob"]:
            paths.append(path.decode("utf-8", "surrogateescape"))
    return paths, None


def newest(root, path):
    """The full object id of the commit `git log -1 --format=%H HEAD -- PATH`
    names in ROOT, PATH read as a literal path, or "" where git names none:
    the newest commit of HEAD's history, under git's default simplification,
    that changed the file."""
    done = gitcmd.git(
        root, "--literal-pathspecs", "log", "-1", "--format=%H", "HEAD", "--", path
    )
    return done.stdout.strip() if done.returncode == 0 else ""


def links(item, root):
    """`(found, why)`: FOUND is `[(path, line)]`, one line of `LINK` for each
    file `listed` gives for ITEM in ROOT, in its order, `path` the file's
    path from the repository's top as git gives it, not encoded; WHY is the
    sentence `listed` gives, or `NO_COMMIT` naming the first file `newest`
    gives no commit, with no line then; None otherwise."""
    paths, why = listed(item, root)
    if why:
        return [], why
    prefix = f"{_top(item, root)}/{DIR}/" if paths else ""
    found = []
    for path in paths:
        commit = newest(root, path)
        if not commit:
            return [], NO_COMMIT.format(path=path)
        alt = encoded(path[len(prefix) :])
        found.append((path, LINK.format(alt=alt, commit=commit, path=encoded(path))))
    return found, None
