"""What a merge commit's resolution changed: the paths where the committed
result differs from git's own merge of its parents, or why that cannot be
read.

`skills/code-review/orchestration.md` *Orchestrator: the pull request opens
once the work item is cleared* states the command.
`skills/code-review/scripts/chain_check.py#follows_inspection` reads this
module's answer for each merge commit after a cleared inspection's commit,
and `skills/code-review/scripts/chain_check.py#merge_owing` for each merge
commit after the last round record's `target:`. Both run `COMMAND` with the
merge after it, so the check's two arms list the same paths where their git
merges under the same configuration. The check adds `SEPARATED`, which changes only how git
separates the paths and leaves them unquoted.

git's own merge is the one the git running the command makes, under that
git's configuration. A conflict that a merge driver named in
`.gitattributes` and defined in the merging machine's config resolved, or
a path a `merge.*` setting of that machine changed, and which the git of
the pull request's runner does not hold, is listed there as a path the
resolution changed. The check's listing is the one that holds the gate, so
the inspection such a merge follows has lapsed at the pull request's check
while the command run on the machine that holds the driver or setting
prints nothing.

`read` judges one commit:

- a commit of exactly two parents for which the command exits 0 changed
  the paths the command prints, and none where it prints nothing, as for a
  merge the running git makes the same way;
- a commit of any other count of parents cannot be read. git remerges a
  merge of two parents alone, and for one of more it exits 0 and prints a
  warning in place of a listing, so the parents are taken from git's own
  listing of the commit (`PARENTS`) and no word of that warning is read;
- a commit for which the command, or the listing of its parents, exits
  non-zero cannot be read, and the reason is the first line git wrote to
  stderr. A git older than 2.36, which does not know `--remerge-diff`,
  answers so for every merge (`lib/gitcmd.py#OLDEST`).

What a commit that cannot be read counts as is its reader's: the
inspection's readers count it as one whose resolution changed a path
outside what may follow the inspection. Each git command goes through
`lib/gitcmd.py#git`, and a command that does not answer is its `Unrun`.
The reading writes nothing to the tree or to a ref.

Standard library only, and Python 3.9 syntax; it imports `gitcmd` beside
it.
"""

import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gitcmd

# The command that prints each path where a merge commit differs from git's
# own merge of its parents, as the orchestrator types it with the merge
# after it. The flag keeps a moved submodule pointer in the listing.
COMMAND = (
    "show",
    "--remerge-diff",
    "--ignore-submodules=none",
    "--format=",
    "--name-only",
)
# The option the reading adds to `COMMAND`: each path ends in a NUL, and git
# quotes none.
SEPARATED = "-z"
# The command that prints a commit followed by its parents, on one line.
PARENTS = ("rev-list", "--no-walk", "--parents")

# One reading, as `read` gives it: the `paths` the resolution changed, in
# the order git prints them, and `why` it cannot be read, else None.
Reading = collections.namedtuple("Reading", "paths why")

# Why a commit of other than two parents cannot be read.
PARENT_COUNT = (
    "it has {count} parent{s}, and git reads the resolution of a merge of two "
    "parents alone"
)
# Why a command that exited non-zero and wrote nothing to stderr cannot be
# read.
EXITED = "`git {command}` exited {code}"


def _failed(done, command):
    """The first line git wrote to stderr in DONE, the completed COMMAND,
    or `EXITED` where it wrote none."""
    first = (done.stderr or "").strip().split("\n", 1)[0].strip()
    return first or EXITED.format(command=" ".join(command), code=done.returncode)


def read(root, merge):
    """`Reading(paths, why)` for the commit MERGE of the repository at ROOT:
    the paths its resolution changed with `why` None, or no path and why it
    cannot be read, as the module docstring gives each answer."""
    listed = gitcmd.git(root, *PARENTS, merge)
    if listed.returncode:
        return Reading((), _failed(listed, PARENTS))
    parents = listed.stdout.split("\n", 1)[0].split()[1:]
    if len(parents) != 2:
        count = len(parents)
        return Reading(
            (), PARENT_COUNT.format(count=count, s="" if count == 1 else "s")
        )
    done = gitcmd.git(root, *COMMAND, SEPARATED, merge)
    if done.returncode:
        return Reading((), _failed(done, COMMAND))
    return Reading(tuple(path for path in done.stdout.split("\0") if path), None)
