# Closing memo: 1796017517-an-ended-run-keeps-the-hook-on

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and format check, at the tree after the review rounds | the orchestrator, by its one broad run |
| The hook's new reading on Linux and Windows, which phase 1 ran on macOS alone | the orchestrator, reading the pull request's CI legs |
| Design D7's claim that a run before its inspection starts no added git command. `_ended`'s `os.path.isfile` guard SURVIVED `agentic mutate`, because `cleared_at_head` answers `False` for an absent file too, so the guard changes cost and not output, and no case counts the git processes the hook starts | the proofer at round 1, reading `hooks/ask-under-automation.py#_ended` |
| Whether a `rev-list` or `diff-tree` of `chain_check.py#follows` that exits non-zero adds a wrong allow that design D4 does not list. `chain_check.py#git` returns `None` there, `follows` reads that as no later commit, and `cleared_at_head` then answers cleared. The reading predates this work and is shared with `agentic pr-body`'s mark | the orchestrator, judging whether it is a finding or a follow-up |

## Not done

nothing
