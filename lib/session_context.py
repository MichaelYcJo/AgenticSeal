"""The context a session carries into its newest model call, read from its
transcript.

A model call is one assistant message that carries a `usage` block whose
context is above zero, and its context is the input side of that block, the
sum of `CONTEXT_FIELDS`: the tokens sent fresh, the tokens written to the
cache and the tokens read from it. A harness writes a message of zeros for a
refused request, which is no model call. `skills/verify/scripts/session_cost.py`
takes the names from here, so the figure a hook reports and the figure a
reading prints are sums of one list.

A row with no `timestamp` is left out, as the reading leaves it: a harness
also writes rows that hold a request it sent, with the messages of the
conversation so far, and no stamp.

Of the transcript, only a sum of usage numbers leaves this module, and nothing
is written.
`hooks/spawn-marks-orchestrator.py` loads it beside `lib/session_mark.py`.

Standard library only, and Python 3.9 syntax: that hook runs on whatever
`python3` starts it.
"""

import json

# The `usage` keys one model call's input is spread over.
CONTEXT_FIELDS = (
    "input_tokens",
    "cache_creation_input_tokens",
    "cache_read_input_tokens",
)


def context_of(usage):
    """The context of one `usage` block: the sum of `CONTEXT_FIELDS`, a field
    that is no whole number counting as 0, and 0 where USAGE is no object."""
    if not isinstance(usage, dict):
        return 0
    values = [usage.get(field) for field in CONTEXT_FIELDS]
    # `bool` is an `int` to Python, and a flag is no count of tokens.
    return sum(v for v in values if type(v) is int)


def newest(path):
    """The context of the newest model call the transcript at PATH holds, or
    None where PATH is no string, the file cannot be opened or it holds no
    model call.

    The newest is the last row that is one, read from the end. The rows of a
    message split over several repeat its input side, so any of them gives it.
    """
    # `open` reads a number as a file descriptor, so only a string is a path.
    if not isinstance(path, str) or not path:
        return None
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            lines = handle.readlines()
    except (OSError, ValueError):
        return None
    for line in reversed(lines):
        try:
            row = json.loads(line)
        except (ValueError, RecursionError):
            continue
        if not isinstance(row, dict) or not row.get("timestamp"):
            continue
        message = row.get("message")
        if not isinstance(message, dict):
            continue
        context = context_of(message.get("usage"))
        if context > 0:
            return context
    return None
