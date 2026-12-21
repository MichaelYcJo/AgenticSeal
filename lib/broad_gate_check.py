"""The `Test runner` key of `agentory/config.json`: its grammar and its one
reader. The module keeps the name the work item gave it, `broad_gate_check`,
since it answers for the check that carries the broad gate.

`agentic pr-wait`, `agentic pr-merge`, `agentic pr-body`, `agentic path` and
the pull request's check (`chain_check.py#broad_gate`) read it. The key says
where the step that runs what the `Broad gate` key's command runs, the lint
and the typecheck with the suite, takes place. `local` is the default: the
orchestrator takes the broad run, `trail/gate.md` records it, and the
inspector reads it. Any other value is the name of one check of the
repository's pull request workflow that runs that command, and that check
passing on the pull request's head is then the broad gate's evidence and no
`trail/gate.md`. `templates/setup/config.md` *Test runner* is the key's home.
Only a person writes a check's name, after confirming that the check runs
that command.

The value is a JSON string: `local`, or a check's name exactly as `gh pr
checks <N> --json name` lists it, on one line, not empty, with no blank at
either end. This module reads no workflow file and no ruleset, so it cannot
tell whether the name stands in the repository's workflow: a mistyped
`local` reads as a name, and the wait that reads the key then fails, naming
the check the pull request does not list. An absent key, the value `local`,
no `config.json` and no records root declare no check: `declared` answers
None. An empty value, a value with a line break or a blank at either end, a
key written twice, a value that is no string, a JSON boolean among them, and
a `config.json` that `lib/config.py` refuses will not read, and `declared`
then answers a refusal and no name: a key that will not read is refused,
never read as absent, since a key read as absent would ask for a record the
repository no longer writes. A check named `local` cannot be declared.

Standard library only, and Python 3.9 syntax, as every module under `lib/`;
it imports `config` beside it.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config

KEY = "Test runner"
# The value that keeps the recorded run, and what an absent key reads as.
LOCAL = "local"

# The characters Python's `str.splitlines` ends a line at, which a check name
# holds none of.
LINE_BREAKS = "\n\r\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029"

WILL_NOT_READ = (
    "`{key}` is {said}, and its value is `local`, or the name of one check, "
    "as `gh pr checks` lists it: one line, not empty, with no blank at "
    "either end"
)


def declared(home):
    """`(check, refusal)` for the key in `<home>/config.json`, HOME the
    records root, "" for none.

      (None, None)     no check is declared: no root, no file, no key, or
                       the value `local`
      (check, None)    the check's name
      (None, refusal)  the file will not read, the key is written twice or
                       holds no string, or its value is empty, or holds a
                       line break or a blank at either end; REFUSAL is one
                       sentence, and the file's own where the file is what
                       will not read
    """
    value, refusal = config.declared_value(home, KEY)
    if refusal is not None:
        return None, refusal
    if value is None or value == LOCAL:
        return None, None
    if value and value == value.strip() and not any(c in value for c in LINE_BREAKS):
        return value, None
    return None, WILL_NOT_READ.format(key=KEY, said=repr(value))
