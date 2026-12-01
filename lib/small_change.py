"""The `Small change` key of `agentory/config.json`, and the count of the
commits after a commit: the key's grammar and its one reader.

`skills/implement/orchestration.md` *A small change* states the test of a
small change, and this module reads its counted clause; its two judged
clauses are an agent's. `templates/setup/config.md` *Small change* is the
key's home. Its value is one JSON object:

  lines  a JSON whole number of 1 or more, 50 where it is left out
  tests  a JSON array of strings, each of one character or more and each a
         glob git reads as a pathspec under its `glob` magic from the top
         of the repository; `**/tests/**`, `**/test/**` and
         `**/__tests__/**` where it is left out, and no path is a test
         where it is empty

An absent key gives both defaults. A member of another name decides
nothing and is named as not read. A value that is not an object, a member
of another JSON type, a member or the key written twice, and a
`config.json` that `lib/config.py` refuses will not read, and the reading
then gives no count and says why (`declared`).

`read` gives the reading of the tail after one commit: each commit HEAD
holds that neither that commit nor the base holds, merge commits left out,
the commits `skills/code-review/scripts/chain_check.py#follows` reads. For
each it takes the paths and the lines git's `--numstat` adds and deletes
for that commit alone, with no rename followed. A path under the work
item's directory is a record and a path a glob of `tests` matches is a
test, and git leaves both out under `exclude` pathspecs, so neither is
counted. The tail is small by count where the counted paths number one or
none and their lines fewer than `lines`. It is not where a counted path
holds a change whose lines git does not count, as a binary file's, or
where the key will not read. The reading writes nothing.

**git is the parser of the globs**, as it is for `lib/file_length.py`'s
`paths`: the module holds no glob grammar of its own. Each git command
goes through `lib/gitcmd.py#git`, and a command that does not answer is
its `Failed`.

Standard library only, and Python 3.9 syntax, as every module under `lib/`;
it imports `config` and `gitcmd` beside it.
"""

import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config
import gitcmd

KEY = "Small change"
LINES, TESTS = "lines", "tests"
MEMBERS = (LINES, TESTS)
LINES_DEFAULT = 50
TESTS_DEFAULT = ("**/tests/**", "**/test/**", "**/__tests__/**")

# One `Small change` value as `declared` reads it, each member's default in
# the place of one left out.
Key = collections.namedtuple("Key", "lines tests")
# One reading, as `read` gives it: the counted `paths` in the order the
# tail first changes them; the `lines` added and deleted in them; whether
# the tail is `small` by count; the `notices`, each a member the key holds
# that its grammar does not name; `why` the tail is not small where no
# count reads it so, else None; and the `bound`, the key's `lines`, None
# where the key will not read.
Reading = collections.namedtuple("Reading", "paths lines small notices why bound")

# A key that will not read, naming what will not; nothing is counted.
UNREADABLE = "`Small change` will not read, so no line is counted: {why}"
GIT_REFUSED = "git does not read the globs of `tests` as pathspecs ({why})"
NO_TAIL = (
    "git does not list the commits after `{commit}` ({why}), so no line is counted"
)
# A counted path whose lines git does not count.
UNCOUNTED = (
    "`{path}` holds a change whose lines git does not count, as a binary "
    "file's, so the commits are not small by count"
)
# What the key holds and its grammar does not name; it decides nothing.
UNKNOWN = "not read: `Small change` holds `{name}`, a member its grammar does not name"
# The count of a tail, as a refusal gives it beside the bound.
COUNTED = (
    "the commits after it change {files} {noun} outside the work item's "
    "records and its tests, with {lines} lines added and deleted, and a "
    "change is small by count at one such file or none and fewer than "
    "{bound} lines, the `lines` of `Small change`"
)


def _said(value):
    """VALUE as a refusal names it: a scalar as JSON writes it, an object or
    an array by its JSON type."""
    if isinstance(value, list):
        return f"a JSON {config.json_type(value)}"
    return json.dumps(value, ensure_ascii=False)


def declared(pairs):
    """`(key, refusal, notices)` for the `Small change` key among PAIRS, a
    config's members as `lib/config.py#config_pairs` gives them, None for
    no file.

      (Key, None, notices)  the key, each member read as written and each
                            member left out at its default, the defaults
                            alone where no member is named `KEY`; one
                            `UNKNOWN` sentence for each member the grammar
                            does not name
      (None, refusal, [])   the key written twice, or a value that will
                            not read: one `UNREADABLE` sentence naming each
                            thing that will not read

    **A key that will not read is refused, never read as its defaults**: a
    written bound read as 50 would leave to the inspector a pass the
    repository wrote to send to a round."""
    values = [value for name, value in (pairs or ()) if name == KEY]
    if not values:
        return Key(LINES_DEFAULT, list(TESTS_DEFAULT)), None, []
    if len(values) > 1:
        why = config.doubled_row(KEY, len(values))
        return None, UNREADABLE.format(why=why), []
    value = values[0]
    if not isinstance(value, config.Members):
        why = f"its value is a JSON {config.json_type(value)}, and it is an object"
        return None, UNREADABLE.format(why=why), []
    counts = collections.Counter(name for name, _value in value)
    whys = [config.doubled_row(name, n) for name, n in counts.items() if n > 1]
    notices = [UNKNOWN.format(name=name) for name in counts if name not in MEMBERS]
    members = dict(value)
    lines = members.get(LINES, LINES_DEFAULT)
    if isinstance(lines, bool) or not isinstance(lines, int) or lines < 1:
        whys.append(
            f"`{LINES}` is {_said(lines)}, and it is a whole number of 1 or more"
        )
    tests = members.get(TESTS, list(TESTS_DEFAULT))
    if not isinstance(tests, list) or isinstance(tests, config.Members):
        whys.append(f"`{TESTS}` is {_said(tests)}, and it is an array of strings")
        tests = []
    for glob in tests:
        if not isinstance(glob, str) or not glob:
            whys.append(
                f"an entry of `{TESTS}` is {_said(glob)}, and each is a string "
                "of one character or more"
            )
    if whys:
        return None, UNREADABLE.format(why="; ".join(whys)), []
    return Key(lines, list(tests)), None, notices


def _stderr(done):
    """The first line git wrote to stderr in DONE."""
    return done.stderr.strip().split("\n", 1)[0].strip()


def read(root, home, item, commit, base):
    """The `Reading` of the tail after COMMIT in the repository at ROOT,
    for the `Small change` key of the root HOME, the work item whose
    directory from the top of the repository is ITEM, and BASE, the ref the
    pull request merges into.

    No root, no `config.json` and no key read the defaults. A config
    `lib/config.py` refuses, a key that will not read, a glob git will not
    read and a commit git cannot list the tail after give no count, with
    `why`. Otherwise each commit of the tail is read by git's `--numstat`
    with the records and the tests left out, and the paths and lines it
    gives are summed."""
    pairs, refusal = config.config_pairs(home)
    if refusal is not None:
        return Reading([], 0, False, [], UNREADABLE.format(why=refusal), None)
    key, refusal, notices = declared(pairs)
    if refusal is not None:
        return Reading([], 0, False, notices, refusal, None)
    listed = gitcmd.git(
        root, "rev-list", "--reverse", "--no-merges", "HEAD", f"^{commit}", f"^{base}"
    )
    if listed.returncode:
        why = NO_TAIL.format(commit=commit, why=_stderr(listed))
        return Reading([], 0, False, notices, why, key.lines)
    left_out = [f":(exclude,literal){item}"]
    left_out += [f":(exclude,glob){glob}" for glob in key.tests]
    paths, total, uncounted = [], 0, None
    for later in listed.stdout.split():
        done = gitcmd.git(
            root,
            "diff-tree",
            "--no-commit-id",
            "--numstat",
            "-z",
            "-r",
            "--root",
            "--no-renames",
            later,
            "--",
            ".",
            *left_out,
        )
        if done.returncode:
            why = UNREADABLE.format(why=GIT_REFUSED.format(why=_stderr(done)))
            return Reading([], 0, False, notices, why, key.lines)
        for entry in done.stdout.split("\0"):
            if not entry:
                continue
            added, deleted, path = entry.split("\t", 2)
            if path not in paths:
                paths.append(path)
            if added == "-" or deleted == "-":
                uncounted = uncounted or path
            else:
                total += int(added) + int(deleted)
    why = UNCOUNTED.format(path=uncounted) if uncounted else None
    held = uncounted is None and len(paths) <= 1 and total < key.lines
    return Reading(paths, total, held, notices, why, key.lines)


def said(reading):
    """The sentence a refusal gives of READING: why there is no count, or
    the count beside the bound."""
    if reading.why is not None:
        return reading.why
    files = len(reading.paths)
    noun = "file" if files == 1 else "files"
    return COUNTED.format(
        files=files, noun=noun, lines=reading.lines, bound=reading.bound
    )
