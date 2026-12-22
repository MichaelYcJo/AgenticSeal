#!/usr/bin/env python3
"""PostToolUse on `Edit`: name to the party that edited a work item's
record each place in the item's records, the edited one among them, that
still holds the words the edit replaced.

The look is `lib/stale_copies.py`'s: which path is a record it reads, which
records it searches, what counts as the words an edit replaced, and the text
that names the places.

The hook reads the call's `tool_name`, which is `Edit`, and of its
`tool_input` the strings `file_path`, `old_string` and `new_string`. It
reads on where `file_path` names a record of the look
(`lib/stale_copies.py#located`), and prints where the look finds a place.

**It fails toward printing nothing.** A payload that is not a JSON object,
a call of another tool, a field that is missing or not a string, a relative
path, a path outside a marked root's work item, a path with a link anywhere
from the root down to the file, an edited file that is not there, a `Write`
call, which `hooks/hooks.json` does not match, and a record that cannot be
read as UTF-8 text each print nothing, and so does anything that raises: the
`__main__` block turns every raise into exit 0. The hook writes nothing,
starts no process and reaches no network. Its command in `hooks/hooks.json`
ends with ` || exit 0`, so the command exits 0 whatever happens, a file its
interpreter cannot load among them.
"""

import json
import os
import sys

LIB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib")


def main():
    """Print the `PostToolUse` object for the payload on stdin where an
    edit left places, and nothing otherwise. A payload that is not a JSON
    object raises here, and the `__main__` block turns every raise into
    exit 0."""
    sys.path.insert(0, LIB)
    import stale_copies

    payload = json.load(sys.stdin)
    if payload.get("tool_name") != "Edit":
        return
    # A `tool_input` that is not an object, and a field that is missing or
    # not a string, raise at the first use below or name no record.
    tool_input = payload["tool_input"]
    path, old, new = (tool_input[k] for k in ("file_path", "old_string", "new_string"))
    located = stale_copies.located(path)
    if located is None:
        return
    item, rel = located
    places = stale_copies.places(item, rel, old, new)
    if not places:
        return
    head = (
        "hooks/edit-leaves-copies.py: words this Edit replaced in `"
        + rel
        + "` still stand in the records of work item "
        + os.path.basename(item)
        + ", outside `trail/` and `inspection.md`:"
    )
    said = {
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": stale_copies.context(head, places),
        }
    }
    sys.stdout.write(json.dumps(said) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    # A console that cannot encode what this prints kills it with stdout
    # empty, which is how a hook says "nothing to see here". `lib/console.py`
    # owns the reasoning and the three decisions behind these lines. They are
    # its loop rather than its `to_utf8()`, because they run before `lib/` is
    # imported, which this script survives the absence of.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)
    try:
        main()
    except BaseException:
        pass
    sys.exit(0)
