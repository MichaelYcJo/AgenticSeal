"""What the base already holds of the records of an earlier part of a work item.

A work item that merges in more than one pull request leaves, after a squash
or a rebase, round records naming commits that the later branch does not
descend from. The records themselves are in the base, and each was judged by
the pull request that brought it there. So a record stands as that judgment
where the same record is held by a *shared commit*: one that
`git merge-base --all HEAD <base>` prints, which HEAD descends from and the
base holds. The base's tip is not read, and the branch's own commits cannot
make the evidence. `docs/checks/the-pull-request-check.md` *What the check
reads at the pull request* states the rule.

`texts` gives each shared commit's copy of one file. `held_target` and
`holds_close` judge a round record by it, for the records arm of
`skills/code-review/scripts/chain_check.py`, and `holds_closed_row` judges a
closing memo, for the records arm of `skills/verify/scripts/gate_records.py`.
Each caller hands in its reader. READ takes a record's text and returns
`(record, errors)`: `record` holds `target` and `findings` for a round record,
as the chain check's `round_of` gives it, and `rows` for a memo, as
`lib/gaps.py#check_text` gives it. A record with an error holds nothing, and
nothing here names it.

Each git command goes through `lib/gitcmd.py#git`: an exit code that is not
zero holds nothing, and a command that does not answer is its `Failed`.

Standard library only, and Python 3.9 syntax, as every module under `lib/`;
it imports `gitcmd` beside it.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gitcmd


def texts(root, base, path):
    """`[(commit, text)]` for each shared commit of HEAD and BASE, in git's
    order, that holds a file at PATH, joined with `/` from the top of the
    repository at ROOT: the commit's id and the file's text. Empty where git
    prints no commit, a command exits non-zero or no such commit holds the
    file. `lib/gitcmd.py#Failed` where git does not answer."""
    listed = gitcmd.git(root, "merge-base", "--all", "HEAD", base)
    if listed.returncode:
        return []
    found = []
    for commit in listed.stdout.split():
        # `cat-file blob` and not `show`, which prints a directory too.
        shown = gitcmd.git(root, "cat-file", "blob", f"{commit}:{path}")
        if shown.returncode == 0:
            found.append((commit, shown.stdout))
    return found


def _records(root, base, path, read):
    """`(commit, record)` for each of `texts` in whose text READ refuses
    nothing."""
    for commit, text in texts(root, base, path):
        record, errors = read(text)
        if not errors:
            yield commit, record


def held_target(root, base, path, read, target):
    """The first shared commit whose record at PATH names the commit TARGET,
    written the same, or None."""
    return next(
        (
            commit
            for commit, record in _records(root, base, path, read)
            if record.target == target
        ),
        None,
    )


def _close(finding):
    """What a close is compared by: the finding's number, the verdict with
    the commit as written, the paths of the finding's `location:` and those
    followed by its close's."""
    return finding.number, finding.verdict, finding.located, finding.paths


def holds_close(root, base, path, read, finding):
    """True where a shared commit's record at PATH closes a finding as
    FINDING is closed (`_close`)."""
    return any(
        _close(held) == _close(finding)
        for _commit, record in _records(root, base, path, read)
        for held in record.findings
    )


def holds_closed_row(root, base, path, read, row):
    """True where a shared commit's memo at PATH holds a row with the `item:`
    value and the `closure:` value of ROW, a closed row. An open row holds no
    `closure:` value, so it is never one."""
    return any(
        (held.item, held.closure) == (row.item, row.closure)
        for _commit, memo in _records(root, base, path, read)
        for held in memo.rows
    )
