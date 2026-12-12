"""This machine's paths, and which lines of a text name one (#1960).

A record a party writes after the gate can quote a command as typed, and a
command typed in a worktree names the worktree's absolute path after `git -C`.
`skills/code-review/scripts/pr_body.py` asks this module which paths are this
machine's and which lines of a record name one, and refuses the record at each
such line.

**Two paths are this machine's, and each is read exactly.**

- The home directory, as `os.path.expanduser("~")` gives it on the platform the
  command runs on: `HOME` or the password database on Linux and macOS,
  `USERPROFILE` on Windows. It is not read where it is no absolute path, such
  as the `~` the expansion returns unchanged where it finds none, or where it
  is the filesystem's root, which every absolute path starts with.
- The path of each worktree of the repository, as `git worktree list
  --porcelain` prints it on its `worktree ` lines, the worktrees that hold no
  branch among them. It is read in the repository `readings` is given, and
  not read where git lists none.

A path is read in the spelling it is given, without a trailing separator, and
also with each `\\` written `/`, so a Windows path is named in either of the
spellings a person types it in.

**A line names a path where it holds the path's text, the character before it
is not a letter, a digit, `_`, `-`, `.` or `~`, and the character after it is
not a letter, a digit, `_` or `-`**, so the home directory `/Users/x/home` is
named by `/Users/x/home/repo`, by `/Users/x/home.` and by `/Users/x/home` at
the line's end, and not by `/Users/x/homer/` or `/Users/x/home-old`. A
worktree at `/app` is named by `/app/x`, `cd /app` and `file:///app/x`, and
not by `src/app/page.tsx`, `./app/x`, `~/app/x` or a URL whose path holds
`/app/`, since a path that ends a longer one or a relative one is no path of
this machine.

**No pattern is read.** A path under another login's home directory, on any
platform, names nothing here: a script blocks only on a fact it reads
exactly (`skills/core/SKILL.md` *The rule a mechanism is kept against*), and
a pattern such as `/Users/` followed by any name is a reading guessed from
words. The temporary directory is not read either: no exact source gives a
script the scratch directory a harness made. A Windows path whose drive
letter is written in the other case, and Git Bash's spelling that opens with
`/c/`, are not read.

Standard library only, and Python 3.9 syntax: `hooks/ask-under-automation.py`
loads `pr_body.py`, which loads this module, on whatever `python3` starts the
hook.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gitcmd

# What `git worktree list --porcelain` opens a worktree's line with.
WORKTREE = "worktree "

# The two kinds of path this machine has, as `named_in` reports them.
HOME = "home"
TREE = "worktree"

# What a line that names one says of it, never the path itself: a `refused:`
# line can be copied into a record that is committed.
NAMES = {
    HOME: "this machine's home directory",
    TREE: "the path of a worktree of this repository",
}

# The two things this module names as not read, each a sentence the line
# opening `agentic pr-body:` carries.
HOME_UNREAD = (
    "this machine's home directory was not read, since it is no absolute path "
    "or is the filesystem's root, so a record naming it is not refused"
)
TREES_UNREAD = (
    "no worktree of the repository was listed by git, so a record naming a "
    "worktree's path is not refused"
)


def _spellings(raw, path):
    """The spellings RAW, a path as the platform PATH, `posixpath` or
    `ntpath`, reads it, goes by, or `[]` where it is no absolute path or is a
    filesystem's root: RAW without trailing separators, `normpath`'s form of
    it, and each of those with `/` for every `\\`."""
    if not raw or not path.isabs(raw):
        return []
    normal = path.normpath(raw)
    if path.dirname(normal) == normal:
        return []
    separators = path.sep + (path.altsep or "")
    found = []
    for spelling in (raw.rstrip(separators), normal):
        for one in (spelling, spelling.replace("\\", "/")):
            if one and one not in found:
                found.append(one)
    return found


def home(expanded=None, path=os.path):
    """The spellings of the home directory, or `[]` where it is not read.
    EXPANDED is what `expanduser("~")` gave, asked of PATH where None, and
    PATH is the platform's path module, `posixpath` or `ntpath`."""
    if expanded is None:
        expanded = path.expanduser("~")
    return _spellings(expanded, path)


def worktrees(cwd, path=os.path):
    """`[spellings]`, one list for each worktree of the repository CWD stands
    in, as `git worktree list --porcelain` prints them. `[]` where git does
    not start or finish, exits non-zero, or lists no worktree that is an
    absolute path other than a filesystem's root."""
    try:
        done = gitcmd.git(cwd, "worktree", "list", "--porcelain")
    except gitcmd.Failed:
        return []
    if done.returncode:
        return []
    found = []
    for line in (done.stdout or "").split("\n"):
        line = line.rstrip("\r")
        if line.startswith(WORKTREE):
            spellings = _spellings(line[len(WORKTREE) :], path)
            if spellings and spellings not in found:
                found.append(spellings)
    return found


def readings(cwd, expanded=None):
    """`(named, notes)`: NAMED holds `(kind, spellings)` for the home
    directory, kind `HOME`, and for each worktree of the repository CWD stands
    in, kind `TREE`, each as `home` and `worktrees` read it, and NOTES the
    sentences `HOME_UNREAD` and `TREES_UNREAD` for what was not read. CWD of
    `""` lists no worktree. EXPANDED stands in for what `expanduser("~")`
    gives, as `home` takes it."""
    named, notes = [], []
    spellings = home(expanded)
    if spellings:
        named.append((HOME, spellings))
    else:
        notes.append(HOME_UNREAD)
    trees = worktrees(cwd) if cwd else []
    named += [(TREE, each) for each in trees]
    if not trees:
        notes.append(TREES_UNREAD)
    return named, notes


def _word(char):
    """Whether CHAR continues a name: a letter, a digit, `_` or `-`."""
    return char.isalnum() or char in "_-"


def names(line, spelling):
    """Whether LINE holds SPELLING where the line starts there or the
    character before it is not one `_word` reads, nor `.` nor `~`, and the
    line ends after it or the character after it is not one `_word` reads. A
    separator before it does not stop it, so `file:///Users/x/home` names
    `/Users/x/home`."""
    start = 0
    while True:
        at = line.find(spelling, start)
        if at < 0:
            return False
        end = at + len(spelling)
        before = at == 0 or not (_word(line[at - 1]) or line[at - 1] in ".~")
        if before and (end == len(line) or not _word(line[end])):
            return True
        start = at + 1


def named_in(text, named):
    """`[(number, kinds)]` for each line of TEXT, `number` 1-based, that names
    a path of NAMED, `readings`' pairs, `kinds` the kinds it names in the
    order `HOME`, `TREE`, each once. Lines are split at `\\n`, so a text read
    with universal newlines numbers its lines as an editor does."""
    found = []
    for number, line in enumerate(text.split("\n"), 1):
        kinds = []
        for kind, spellings in named:
            if kind not in kinds and any(names(line, one) for one in spellings):
                kinds.append(kind)
        if kinds:
            found.append((number, kinds))
    return found
