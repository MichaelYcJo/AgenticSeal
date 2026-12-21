"""The `Broad gate check` key of `agentory/config.json`: its grammar and its
one reader.

`agentic pr-wait`, `agentic pr-merge`, `agentic pr-body`, `agentic path` and
the pull request's check (`chain_check.py#broad_gate`) read it. A repository
whose pull request workflow runs what the `Broad gate` key's command runs, in
a check of one name, declares that name here, and the broad gate's evidence is
then that check on the pull request's head and no `trail/gate.md`. A
repository that declares no check writes the value `none`, or no key, and
the recorded run stands. Only a person writes a check's name, after
confirming that it runs what the `Broad gate` command runs.
`templates/setup/config.md` *Broad gate check* is the key's home.

The value is a JSON string naming one check exactly as `gh pr checks <N>
--json name` lists it: one line, with no blank at either end. This module
reads no workflow file and no ruleset, so it cannot tell whether the name
stands in the repository's workflow; the wait that reads the key fails where
the pull request lists no check of that name. An absent key, the value
`none`, an empty value, no `config.json` and no records root declare nothing:
`declared` answers None. A check named `none` cannot be declared. Any other value that is no such name, a key written twice, a value that
is no string and a `config.json` that `lib/config.py` refuses will not read,
and `declared` then answers a refusal and no name: a key that will not read is
refused, never read as absent, since a key read as absent would ask for a
record the repository no longer writes.

Standard library only, and Python 3.9 syntax, as every module under `lib/`;
it imports `config` beside it.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config

KEY = "Broad gate check"
# The value that writes the key off: it reads as an absent key does, so a
# repository that opens its `config.json` sees the switch and its default.
OFF = "none"

# The characters Python's `str.splitlines` ends a line at, which a check name
# holds none of.
LINE_BREAKS = "\n\r\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029"

WILL_NOT_READ = (
    "`{key}` is {said}, and its value is the name of one check, as `gh pr "
    "checks` lists it: one line, with no blank at either end"
)


def declared(home):
    """`(check, refusal)` for the key in `<home>/config.json`, HOME the
    records root, "" for none.

      (None, None)     nothing is declared: no root, no file, no key, the
                       value `none` or an empty value
      (check, None)    the check's name
      (None, refusal)  the file will not read, the key is written twice or
                       holds no string, or its value holds a line break or a
                       blank at either end; REFUSAL is one sentence, and the
                       file's own where the file is what will not read
    """
    value, refusal = config.declared_value(home, KEY)
    if refusal is not None:
        return None, refusal
    if not value or value == OFF:
        return None, None
    if value != value.strip() or any(c in value for c in LINE_BREAKS):
        return None, WILL_NOT_READ.format(key=KEY, said=repr(value))
    return value, None
