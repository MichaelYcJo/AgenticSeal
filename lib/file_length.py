"""The `File length` key of `agentory/config.json`, and the reading of the
files it names: its grammar and its one reader.

A repository states its file lengths in one key, whose value is one JSON
object, and the plugin sets no number of its own.
`templates/setup/config.md` *File length* is the key's home:

  guide       a JSON whole number of 1 or more
  limit       a JSON whole number of 1 or more, no smaller than `guide`
  paths       a JSON array of strings, each a glob git reads as a pathspec
              under its `glob` magic from the top of the repository: `*`
              matches within one directory, a leading `**/` in every
              directory, a trailing `/**` everything inside
  exceptions  a JSON object, each member's name one file's path from the
              top joined with `/`, each value the reason it stays, a
              string holding one character or more that is not white space

Each member may be left out. A member of another name is named as not read
and decides nothing. A value of another shape, a member written twice at
either level, and the key written twice are one refusal, and nothing is
counted (`declared`).

`read` gives the reading of one tree, HEAD's, for one key and one base: the
files counted, each with its count; the files past `limit` that no
exception names, each refused at its own path; the files grown past
`guide`, each past it and longer than at the base's merge base with HEAD,
each a notice at its own path that refuses nothing, with the guide they
were read under; and what it names as not read. A counted file is a
regular file of HEAD's tree that one or more globs match. A symbolic link
and a submodule entry are not. Its count is `line_count`'s. No rename is
followed, and a path with no regular file at the base counts 0 there. The
reading writes nothing.

**git is the parser of the globs and the listing.** Each glob reaches `git
diff-tree` with `:(glob)` before it, against the empty tree, so git names
the paths as it names every path the check reads. The standard library's
`fnmatch` lets `*` cross a `/`, and the interpreter floor `lib/launch.py`
holds is below the `pathlib` and `glob` that read `**`, so the module holds
no glob grammar of its own. Each git command goes through
`lib/gitcmd.py#git` and takes its paths with `-z`.

**The config is read through `lib/config.py#config_pairs`**, the one place
the file is opened, from the root the caller hands in, which
`lib/optin.py#home_at` resolves: the tree's in shared mode, the one under
the common git directory in local mode, where a check in CI finds none.
`skills/code-review/scripts/chain_check.py` prints the reading's lines on
every pull request, `skills/verify/scripts/gate_report.py` names its
grown files in its report, and `skills/verify/scripts/gate_file.py` in the
`grew:` line of the run block it records. Each line is `(path, sentence)`: a refusal or a notice at a
counted file's path, or at the config's path, from the top of the
repository where the root stands in the tree and as it stands on the disk
where the root is local.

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

KEY = "File length"
GUIDE, LIMIT, PATHS, EXCEPTIONS = "guide", "limit", "paths", "exceptions"
MEMBERS = (GUIDE, LIMIT, PATHS, EXCEPTIONS)
# The modes of a regular file in a git tree. A symbolic link is `120000`
# and a submodule entry `160000`, and neither is counted.
REGULAR = ("100644", "100755")

# One `File length` value as `declared` reads it: each member as written,
# None for a count left out, an empty list and an empty dict for the other
# two.
Key = collections.namedtuple("Key", "guide limit paths exceptions")
# One reading, as `read` gives it: `counted` as `(path, count)` in git's
# order; `refused` as `(path, count)`, each past `limit` with no exception;
# `grew` as `(path, count, count at the base)`, each past `guide` and longer
# than at the base, in git's order; `refusals` and `notices` as `(path,
# sentence)`; and `guide`, the key's guide where the reading counted files
# under one, which the gate's `grew:` line names, and None otherwise.
Reading = collections.namedtuple(
    "Reading", "counted refused grew refusals notices guide", defaults=(None,)
)

# A counted file past the limit that no exception names, at its own path.
REFUSED = (
    "{count} lines, past the `limit` of {limit} that `File length` sets: split "
    "the file, or name its path in the key's `exceptions` with the reason it "
    "stays this long"
)
# A key that will not read, at the config, naming what will not; nothing is
# counted.
UNREADABLE = "`File length` will not read, so no file is counted: {why}"
GIT_REFUSED = "git does not read `{glob}` of `paths` as a pathspec{why}"
# An exception written twice, in the words `lib/config.py#doubled_row` gives
# a key of `config.json` written twice.
DOUBLED_EXCEPTION = "`{path}` in `exceptions` appears {count} times — one value"
# A key that names nothing to count, at the config.
NO_PATH = "`File length` names no glob in `paths`, so no file is counted"
NO_COUNT = "`File length` names neither a `guide` nor a `limit`, so no file is counted"
# What the reading does not read, each at the config, and none decides.
UNKNOWN = "not read: `File length` holds `{name}`, a member its grammar does not name"
NO_MATCH = "not read: `{glob}` in `File length`'s `paths` matches no file of HEAD"
EXCUSES_NOTHING = (
    "not read: `{path}` in `File length`'s `exceptions` is not a counted file "
    "past the `limit`, so it excuses nothing"
)
NO_FORK = (
    "not read: HEAD and the base share no commit, so no file is named as grown "
    "past the `guide` of `File length`"
)
# A counted file the change grew past the guide, at its own path. It refuses
# nothing. Its words "the change grew it past the `guide`" stand in no other
# line of the check, so a quote of the notice can be counted.
GREW = (
    "{count} lines, up from {was} at the merge base: the change grew it past "
    "the `guide` of {guide} that `File length` sets, which refuses nothing; "
    "whether the file still holds one subject is judged at review"
)


def line_count(data):
    """The line count of DATA, a file's bytes: its line feeds, plus one
    where it is not empty and does not end with one, whatever it holds."""
    feeds = data.count(b"\n")
    return feeds + 1 if data and not data.endswith(b"\n") else feeds


def _said(value):
    """VALUE as a refusal names it: a scalar as JSON writes it, an object or
    an array by its JSON type."""
    if isinstance(value, list):
        return f"a JSON {config.json_type(value)}"
    return json.dumps(value, ensure_ascii=False)


def _doubled(members):
    """The names written more than once among MEMBERS, `(name, value)`
    pairs, each once and in file order, with how many times."""
    counts = collections.Counter(name for name, _value in members)
    seen, doubled = set(), []
    for name, _value in members:
        if counts[name] > 1 and name not in seen:
            seen.add(name)
            doubled.append((name, counts[name]))
    return doubled


def _whole(name, value):
    """Why VALUE, the member NAME, is no whole number of 1 or more, or
    None. A boolean and a number written with a fraction or an exponent are
    none."""
    if isinstance(value, int) and not isinstance(value, bool) and value >= 1:
        return None
    return f"`{name}` is {_said(value)}, and it is a whole number of 1 or more"


def declared(pairs):
    """`(key, refusal, notices)` for the `File length` key among PAIRS, a
    config's members as `lib/config.py#config_pairs` gives them, None for
    no file.

      (None, None, [])        no file, or no member named `KEY`
      (Key, None, notices)    the key, each member read as written, and one
                              `UNKNOWN` sentence for each member the
                              grammar does not name
      (None, refusal, [])     the key written twice, or a value that will
                              not read: one `UNREADABLE` sentence naming
                              each thing that will not read

    **A key that will not read is refused, never read as absent**: a
    written limit read as none would pass every file it was written to
    stop."""
    if pairs is None:
        return None, None, []
    values = [value for name, value in pairs if name == KEY]
    if not values:
        return None, None, []
    if len(values) > 1:
        why = config.doubled_row(KEY, len(values))
        return None, UNREADABLE.format(why=why), []
    value = values[0]
    if not isinstance(value, config.Members):
        why = f"its value is a JSON {config.json_type(value)}, and it is an object"
        return None, UNREADABLE.format(why=why), []
    whys = [config.doubled_row(name, n) for name, n in _doubled(value)]
    notices = [UNKNOWN.format(name=name) for name, _v in value if name not in MEMBERS]
    members = dict(value)
    counts = {}
    for name in (GUIDE, LIMIT):
        if name in members:
            why = _whole(name, members[name])
            if why:
                whys.append(why)
            else:
                counts[name] = members[name]
    if GUIDE in counts and LIMIT in counts and counts[GUIDE] > counts[LIMIT]:
        whys.append(
            f"`{GUIDE}` is {counts[GUIDE]} and `{LIMIT}` {counts[LIMIT]}, and the "
            "guide is no greater than the limit"
        )
    paths = members.get(PATHS, [])
    if not isinstance(paths, list) or isinstance(paths, config.Members):
        whys.append(f"`{PATHS}` is {_said(paths)}, and it is an array of strings")
        paths = []
    for glob in paths:
        if not isinstance(glob, str):
            whys.append(f"an entry of `{PATHS}` is {_said(glob)}, and each is a string")
    excepted = members.get(EXCEPTIONS, config.Members())
    if not isinstance(excepted, config.Members):
        whys.append(f"`{EXCEPTIONS}` is {_said(excepted)}, and it is an object")
        excepted = config.Members()
    for path, n in _doubled(excepted):
        whys.append(DOUBLED_EXCEPTION.format(path=path, count=n))
    for path, reason in excepted:
        which = f"the reason for `{path}` in `{EXCEPTIONS}`"
        if not isinstance(reason, str):
            whys.append(f"{which} is {_said(reason)}, and it is a string")
        elif not reason.strip():
            whys.append(f"{which} is blank, and it is a person's words")
    if whys:
        return None, UNREADABLE.format(why="; ".join(whys)), []
    key = Key(counts.get(GUIDE), counts.get(LIMIT), list(paths), dict(excepted))
    return key, None, notices


def _place(root, home):
    """The path of HOME's `config.json` as a line names it: from the top of
    the repository at ROOT, joined with `/`, where it stands in the tree, and
    as it stands on the disk where it does not, as a local root does."""
    path = config.config_path(home)
    real, top = os.path.realpath(path), os.path.realpath(root)
    if gitcmd.inside(real, top):
        return gitcmd.git_path(os.path.relpath(real, top))
    return path


def _empty_tree(root):
    """The id of the empty tree in the repository at ROOT, asked of git so a
    repository of either hash function answers its own."""
    done = gitcmd.git(
        root, "hash-object", "-t", "tree", "--stdin", given="", check=True
    )
    return done.stdout.strip()


def _entries(root, empty, commit, pathspecs):
    """`(entries, None)`, the entries of COMMIT's tree that PATHSPECS match,
    as `{path: (mode, blob)}`, or `(None, why)` where git exits non-zero,
    WHY being the first line it wrote to stderr. EMPTY is the empty tree,
    which `diff-tree` compares COMMIT against, so every entry is an
    addition and none is paired with another."""
    done = gitcmd.git(
        root, "diff-tree", "-r", "-z", "--no-renames", empty, commit, "--", *pathspecs
    )
    if done.returncode:
        return None, done.stderr.strip().split("\n", 1)[0].strip()
    fields = done.stdout.split("\0")
    entries = {}
    for at in range(0, len(fields) - 1, 2):
        meta = fields[at].split()
        if len(meta) >= 5:
            entries[fields[at + 1]] = (meta[1], meta[3])
    return entries, None


def _counts(root, blobs):
    """`{blob: count}` for BLOBS, read by one `git cat-file --batch`, each
    by the size its header gives. `lib/gitcmd.py#Failed` where git answers a
    blob with no content."""
    unique = list(dict.fromkeys(blobs))
    if not unique:
        return {}
    given = "".join(f"{blob}\n" for blob in unique).encode()
    out = gitcmd.git(
        root, "cat-file", "--batch", given=given, binary=True, check=True
    ).stdout
    counts, at = {}, 0
    for blob in unique:
        end = out.index(b"\n", at)
        line = out[at:end]
        header = line.split()
        at = end + 1
        if len(header) != 3 or not header[2].isdigit():
            said = gitcmd.decoded(line)
            raise gitcmd.Failed(
                ["git", "cat-file", "--batch"],
                f"`git cat-file --batch` answered `{said}` for the blob {blob}",
            )
        size = int(header[2])
        counts[blob] = line_count(out[at : at + size])
        at += size + 1
    return counts


def _ordered(paths):
    """PATHS in git's order: by their bytes, `/` included."""
    return sorted(paths, key=lambda path: path.encode("utf-8"))


def read(root, home, fork):
    """The `Reading` of HEAD's tree in the repository at ROOT, for the
    `File length` key of the root HOME and the commit FORK, the merge base
    of HEAD and the base, or None where they share none.

    No root, no `config.json` and no key are an empty reading, with no line.
    A config `lib/config.py` refuses, a key that will not read and a glob
    git will not read are one refusal at the config, and nothing is
    counted. A key that names no glob, or no count, counts nothing and is
    one notice there. Otherwise each glob is listed by git at HEAD, each
    counted file past the limit that no exception names is refused at its
    own path, and each member the grammar does not name, each glob that
    matches no path and each exception that excuses no file is a notice at
    the config. Where the key holds a guide and a counted file is past it,
    the files at FORK are listed by the same globs, and each file grown past
    the guide is a notice at its own path, after the notices at the config;
    with no FORK, the grown files are one notice at the config, and the
    limit is judged as before."""
    if not home:
        return Reading([], [], [], [], [])
    where = _place(root, home)
    pairs, refusal = config.config_pairs(home)
    if refusal is not None:
        return Reading([], [], [], [(where, UNREADABLE.format(why=refusal))], [])
    key, refusal, said = declared(pairs)
    if refusal is not None:
        return Reading([], [], [], [(where, refusal)], [])
    if key is None:
        return Reading([], [], [], [], [])
    notices = [(where, sentence) for sentence in said]
    if not key.paths:
        return Reading([], [], [], [], [*notices, (where, NO_PATH)])
    if key.guide is None and key.limit is None:
        return Reading([], [], [], [], [*notices, (where, NO_COUNT)])
    empty = _empty_tree(root)
    regular, unmatched = {}, []
    for glob in key.paths:
        entries, why = _entries(root, empty, "HEAD", [f":(glob){glob}"])
        if entries is None:
            why = GIT_REFUSED.format(glob=glob, why=f" ({why})" if why else "")
            return Reading([], [], [], [(where, UNREADABLE.format(why=why))], [])
        if not entries:
            unmatched.append(glob)
        for path, (mode, blob) in entries.items():
            if mode in REGULAR:
                regular[path] = blob
    counts = _counts(root, regular.values())
    counted = [(path, counts[regular[path]]) for path in _ordered(regular)]
    limit = key.limit
    refused = [
        (path, count)
        for path, count in counted
        if limit is not None and count > limit and path not in key.exceptions
    ]
    refusals = [(path, REFUSED.format(count=c, limit=limit)) for path, c in refused]
    notices += [(where, NO_MATCH.format(glob=glob)) for glob in unmatched]
    lengths = dict(counted)
    for path in key.exceptions:
        if limit is None or lengths.get(path, 0) <= limit:
            notices.append((where, EXCUSES_NOTHING.format(path=path)))
    grew = []
    past = [
        (path, count)
        for path, count in counted
        if key.guide is not None and count > key.guide
    ]
    if past and fork is None:
        notices.append((where, NO_FORK))
    elif past:
        globs = [f":(glob){glob}" for glob in key.paths]
        entries, why = _entries(root, empty, fork, globs)
        if entries is None:
            raise gitcmd.Failed(
                ["git", "diff-tree", fork], f"`git diff-tree` at {fork}: {why}"
            )
        before = {
            path: blob
            for path, (mode, blob) in entries.items()
            if mode in REGULAR and path in lengths
        }
        earlier = _counts(root, before.values())
        for path, count in past:
            was = earlier[before[path]] if path in before else 0
            if count > was:
                grew.append((path, count, was))
    notices += [
        (path, GREW.format(count=count, was=was, guide=key.guide))
        for path, count, was in grew
    ]
    return Reading(counted, refused, grew, refusals, notices, key.guide)
