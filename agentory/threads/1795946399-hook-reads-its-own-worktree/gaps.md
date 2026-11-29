# Closing memo: 1795946399-hook-reads-its-own-worktree

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check (contract rule 2) | the orchestrator |
| The reader on Windows. Git prints the top directory with `/` there, which `lib/routing.py#own_declarations` normalises, and `tests/lib/test_routing.py` `test_accepts_a_worktree_path_git_spells_otherwise_in_its_native_spelling` imitates that spelling on macOS. Phase 1 ran on macOS alone, `test_refuses_a_listing_from_a_git_that_exited_non_zero` skips on Windows, and no leg starts the command's `py -3` half | the `tests` workflow's Windows legs at the pull request, read by the orchestrator; the `py -3` half, the repository owner on Windows hardware, as `README.md` *Limits* names for every hook |
| Whether `cwd` in the harness's `PreToolUse` payload follows a session's `cd` into a linked worktree, which decides whether an orchestrator working there through its shell is refused; no case runs the harness | the proofer's rounds, by reading; otherwise the owner |

## Not done

`frame/questions.md` Q1 stays open for the owner, and the phase built on its default: a session whose calls are made from the main checkout while it builds a work item in a linked worktree is no longer refused for that work item, and is refused for the run whose branch the main checkout has checked out.
