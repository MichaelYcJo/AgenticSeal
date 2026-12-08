"""The base a reader in a checkout reads a cleared inspection against.

`skills/code-review/scripts/pr_body.py#cleared_at_head` and
`skills/code-review/scripts/chain_check.py#follows_inspection` list the
commits after the commit an inspection clears, less the commits of a base.
A checkout holds no pull request to name that base, and the base named by
the inspection's own `target:` line stands where it stood when the
inspection was written, so a base that moved after it, and was merged in
cleanly, would read as commits of the branch. The base this module gives
stands where the base stood when it was merged in: the second parent of the
newest merge on HEAD's first-parent line. Two readers take it:
`hooks/ask-under-automation.py`, to tell a run that has ended, and
`skills/code-review/scripts/run_path.py`, to tell a cleared inspection that
has lapsed and to ask the records arm and the broad gate arm of
`skills/code-review/scripts/chain_check.py`.

Nothing here judges that the newest merge brought the base. A merge of
another branch gives that branch's tip, and the base's commits then read as
following the inspection or not by that tip. What a merge changed in its
resolution is `lib/merge_resolution.py`'s.

Standard library only, and Python 3.9 syntax: the hook that loads it runs
on whatever `python3` starts it.
"""

import gitcmd

# The git command that prints the newest merge on HEAD's first-parent line
# followed by its parents, or nothing where that line holds no merge.
NEWEST_MERGE = (
    "rev-list",
    "-n",
    "1",
    "--merges",
    "--first-parent",
    "--parents",
    "HEAD",
)


def second_parent(root):
    """The second parent of the newest merge on HEAD's first-parent line of
    the checkout at ROOT, as the id git prints it, or None where git prints
    fewer than three ids: no merge there, no commit, or a command that
    exits non-zero, which prints nothing. `lib/gitcmd.py#Failed` where git
    does not start or does not finish."""
    parents = gitcmd.git(root, *NEWEST_MERGE).stdout.split()
    return parents[2] if len(parents) >= 3 else None
