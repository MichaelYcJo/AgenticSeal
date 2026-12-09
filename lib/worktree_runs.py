"""The runs of the other worktrees of a clone: which work items they have
checked out, answered by the orchestrator, whose run has not ended.

`hooks/ask-under-automation.py` reads them for a session whose mark stands
(`lib/session_mark.py`), as its second reading, the session's reading. The
first reading, the worktree's, is `lib/routing.py#own_declarations`: the
work items of the worktree a call is made from. This one reads each other
worktree of the clone the way that reads its own, so the hook asks the same
three things of a work item in either: its `routing.md` is one the branch
checked out in that worktree names, its `Automation` row does not read `no`,
and its run has not ended. It adds a fourth for the work item of another
worktree: its `routing.md` holds the orchestrator's answer line once
(`lib/routing.py#orchestrator_lines`), which is how a declaration says the
orchestrator chose its rows, under `agentic`.

**It fails toward giving no work item.** A `git worktree list` that does not
start or exits non-zero lists no worktree; a worktree whose directory is gone
or in which git fails is skipped, and the others are still read. A wrong
allow is a question that should have waited, which costs one question.

Standard library only, and Python 3.9 syntax: the hook that calls it runs on
whatever `python3` starts it.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gitcmd
import optin
import routing

# The words `git worktree list --porcelain` opens a worktree's line and its
# branch's line with.
WORKTREE = "worktree "
BRANCH = "branch "


def worktrees(cwd):
    """`[(path, branch)]` for each worktree of the clone CWD stands in that
    has a branch checked out, as `git worktree list --porcelain` prints
    them. A detached worktree and a bare one hold no work item's branch and
    are left out. `[]` where git does not start or does not finish, or exits
    non-zero."""
    try:
        done = gitcmd.git(cwd, "worktree", "list", "--porcelain")
    except gitcmd.Failed:
        return []
    if done.returncode:
        return []
    found, path = [], ""
    for line in (done.stdout or "").split("\n"):
        line = line.rstrip("\r")
        if line.startswith(WORKTREE):
            path = os.path.normpath(line[len(WORKTREE) :])
        elif line.startswith(BRANCH + routing.BRANCH_REF) and path:
            found.append((path, line[len(BRANCH + routing.BRANCH_REF) :]))
    return found


def _same(one, other):
    """Whether two paths name one directory: `realpath` on each, since a
    worktree is listed by the path it was made at and the call's `cwd` may
    stand under a link of it."""
    return os.path.realpath(one) == os.path.realpath(other)


def other_runs(cwd, ended):
    """`(runs, unread)` for each worktree of the clone CWD stands in but the
    one CWD stands in.

    `runs` holds `(name, branch, worktree)` for each work item whose
    `routing.md` the branch checked out in that worktree names, whose
    `Automation` row does not read `no` (an absent or unreadable row among
    them, as the worktree's reading keeps it), whose `routing.md` holds the
    orchestrator's answer line once, and for which `ended(item, worktree)`
    is false. `ended` is the hook's reading of `inspection.md` at that
    worktree's HEAD, handed the work item's directory and the worktree; it
    answers false where it could not read, so the work item is kept.

    `unread` holds `(name, worktree, line)` for each line, in the
    `routing.md` of a work item of those worktrees whose row does not read
    `no` and that `runs` does not hold for want of the answer line, that
    `lib/routing.py#orchestrator_lines` names as near: it opens with
    `Answered` and holds `orchestrator` and is not the line. The hook names
    them as not read when it refuses for another work item. Whether such a
    line meant the orchestrator's answer is the judgment of the party that
    reads the refusal."""
    here = optin.repo_root(cwd)
    runs, unread = [], []
    for top, branch in worktrees(cwd):
        if here and _same(top, here):
            continue
        try:
            found = routing.declarations(top)
        except (Exception, SystemExit):
            continue
        for path, parsed in found:
            if parsed["branch"] != branch:
                continue
            if parsed["automation"] == routing.AUTOMATION_NO:
                continue
            name = os.path.basename(os.path.dirname(path))
            exact, near = routing.orchestrator_answer(path)
            if exact != 1:
                unread += [(name, top, line) for line in near]
                continue
            if not ended(os.path.dirname(path), top):
                runs.append((name, branch, top))
    return runs, unread
