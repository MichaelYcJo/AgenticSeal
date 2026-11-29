# Closing memo: 1795946399-hook-reads-its-own-worktree

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check (contract rule 2) | the orchestrator |
| Whether `cwd` in the harness's `PreToolUse` payload follows a session's `cd` into a linked worktree, which decides whether an orchestrator working there through its shell is refused; no case runs the harness | the proofer's rounds, by reading; otherwise the owner |

## Not done

`frame/questions.md` Q1 stays open for the owner, and the phase built on its default: a session in the main checkout that runs a work item in a linked worktree is not refused at its question there.
