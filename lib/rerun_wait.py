"""The `Rerun wait` key of `agentory/config.json`: its grammar and its one
reader.

`agentic pr-wait` and `agentic pr-merge` read it. A repository that reruns
a job GitHub cancelled for want of a runner declares here how many seconds
the wait holds that job's check as pending for the rerun to start, and a
repository that reruns nothing writes no key. `templates/setup/config.md`
*Rerun wait* is the key's home.

The value is a JSON string of one or more of the digits `0` to `9` and no
other character, naming a whole number of seconds of 1 or more, as `"300"`
does. No number is its upper bound: the bound is the limit of Python's own
conversion of a string of digits to an integer, which counts leading zeros
and which the interpreter sets, so `declared` asks `int` and takes its
refusal as the answer, at whatever limit the interpreter holds. An absent
key, an empty value, no `config.json` and no records root declare nothing:
`declared` answers None. Any other value, a value past that limit among
them, a key written twice, a value that is no string and a `config.json`
that `lib/config.py` refuses will not read, and `declared` then answers a
refusal and no number: a key that will not read is refused, never read as
absent.

Standard library only, and Python 3.9 syntax, as every module under `lib/`;
it imports `config` beside it.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config

KEY = "Rerun wait"

# The digits `0` to `9` alone: `str.isdigit` and `\d` read other scripts'
# digits too, and a value with one of them is no number of this grammar.
GRAMMAR = re.compile("[0-9]+")

WILL_NOT_READ = (
    "`{key}` is {said}, and its value is a string of the digits 0 to 9 alone "
    'naming a whole number of seconds of 1 or more, as "300" does'
)


def declared(home):
    """`(seconds, refusal)` for the key in `<home>/config.json`, HOME the
    records root, "" for none.

      (None, None)     nothing is declared: no root, no file, no key or an
                       empty value
      (seconds, None)  the whole number of seconds, 1 or more
      (None, refusal)  the file will not read, the key is written twice or
                       holds no string, or its value is not of the
                       grammar; REFUSAL is one sentence, and the file's
                       own where the file is what will not read
    """
    value, refusal = config.declared_value(home, KEY)
    if refusal is not None:
        return None, refusal
    if not value:
        return None, None
    seconds = 0
    if GRAMMAR.fullmatch(value):
        try:
            seconds = int(value)
        except ValueError:
            # Past the interpreter's limit on a string of digits (G16).
            pass
    if seconds < 1:
        return None, WILL_NOT_READ.format(key=KEY, said=repr(value))
    return seconds, None
