"""Whether a session's environment holds Owlery's Owl Chain (#1691).

Owlery is a desktop app that runs the same method in a Claude Code pane. Its
daemon sets `OWLERY_CHAIN`, the path of the chain command's launcher, in the
environment of a pane that carries the Owl Chain, and in no other process: a
pane of a work item on Owlery's direct route and a shell pane hold none of
it. A session that holds the variable has Owlery's head in its system
prompt, which takes the route from Owlery's chain command, so a text of the
plugin that names the session's first step would be a second one there.

**This module reads nothing but the environment it is handed.** The
variable is Owlery's and no opt-in signal: `optin.py` alone says whether a
repository runs the IADD process, and every hook, skill and `agentic`
command reads the repository that way whatever this module answers.

Python 3.9 syntax: a hook runs under whatever `python3` the harness finds,
3.9 on a stock macOS.
"""

# The variable Owlery's daemon sets in a pane that carries its Owl Chain.
VARIABLE = "OWLERY_CHAIN"


def holds(environ):
    """True where ENVIRON, a mapping of names to values, holds `VARIABLE`
    with a value of one character or more, whatever the value. False where
    the variable is absent, its value is empty, the value is not a string,
    or ENVIRON is None."""
    if environ is None:
        return False
    value = environ.get(VARIABLE)
    return isinstance(value, str) and len(value) > 0
