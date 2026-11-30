# Closing memo: 1796017517-an-ended-run-keeps-the-hook-on

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and format check, at the tree after the review rounds | the orchestrator, by its one broad run |
| The hook's new reading on Linux and Windows, which phase 1 ran on macOS alone | the orchestrator, reading the pull request's CI legs |
| closed Design D7's claim that a run before its inspection starts no added git command. `_ended`'s `os.path.isfile` guard SURVIVED `agentic mutate`, because `cleared_at_head` answers `False` for an absent file too, so the guard changes cost and not output, and no case counts the git processes the hook starts | round 1 executed the probe `test_tmp_git_count.py` at `f9fb5ed8a`: one `git` with no `inspection.md`, seven with a cleared one (`trail/rounds/round-1.md` *Confirmations* and *Probes*) |
| closed whether a `rev-list` or `diff-tree` of `chain_check.py#follows` that exits non-zero adds a wrong allow that design D4 does not list | design D4 lists it since `9ed4a07ef`, in round 1's wording since `bdd7cf4b6`, and the hook's docstring since `e81f30c41` |

## Not done

nothing
