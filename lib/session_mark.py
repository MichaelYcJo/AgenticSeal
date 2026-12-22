"""The mark a session gets when it spawns one of the plugin's agents.

`hooks/spawn-marks-orchestrator.py` writes it and
`hooks/ask-under-automation.py` reads it. A session that has spawned one of
the plugin's agents has its batch behind it, because the caller asks the
routing batch before it spawns a framer or a crafter
(`agents/framer.md` *Rules*), or it continues a run whose batch another
session put. A session that opens a new request has spawned nothing, so it is
refused nothing for another worktree's run. The call that makes the mark is
the session's first such spawn, at which the writing hook prints the
session's context.

The mark is an empty file named for the session, in `MARKS_DIR` under the
clone's common git directory, which every linked worktree of the clone
shares and git never commits. Its presence is the whole signal, so it holds
no code, no path and no prompt. Nothing prunes it: a mark refuses nothing
where no live work item stands in another worktree
(`hooks/ask-under-automation.py`), and a pruning by age would unmark a run
that outlasts the age.

Everything here fails toward no mark: a `session_id` that cannot name a file
is none, a directory that cannot be written leaves no mark, and one that
cannot be read gives none. A call let through that should have waited costs
one question, and a call refused that should have gone through is the
outage `docs/running/what-a-script-gates.md` *The checks* keeps the hook
from.

Standard library only, and Python 3.9 syntax: the hook that writes it runs
on whatever `python3` starts it.
"""

import os
import re

# The directory of marks under the common git directory.
MARKS_DIR = "agentic-session-marks"

# A `session_id` that can name a file on every platform: it opens with a
# letter or a digit, holds only those and `.`, `_` and `-`, and is at most
# 128 characters. Anything else, a path separator among it, names no file.
NAMEABLE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}")


def _path(common, session_id):
    """The mark's path, or "" where COMMON is empty or SESSION_ID is not a
    string `NAMEABLE` reads whole."""
    if not common or not isinstance(session_id, str):
        return ""
    if not NAMEABLE.fullmatch(session_id):
        return ""
    return os.path.join(common, MARKS_DIR, session_id)


def mark(common, session_id):
    """Mark SESSION_ID for the clone whose common git directory is COMMON,
    and say whether this call made the mark.

    The file is opened for exclusive creation, so where several spawns of one
    session arrive at once, one call makes it and the others find it there.
    False for those, for a mark already standing, which is left as it is, and
    where the session or the directory cannot be written."""
    path = _path(common, session_id)
    if not path:
        return False
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "x", encoding="utf-8"):
            pass
    except OSError:
        return False
    return True


def marked(common, session_id):
    """Whether the mark of SESSION_ID stands under COMMON. False where it
    cannot be told: the file's presence is all that is read."""
    path = _path(common, session_id)
    try:
        return bool(path) and os.path.isfile(path)
    except OSError:
        return False
