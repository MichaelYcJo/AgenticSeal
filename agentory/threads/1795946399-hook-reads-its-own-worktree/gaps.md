# Closing memo: 1795946399-hook-reads-its-own-worktree

## Not verified

| Item | Who must answer |
|---|---|
| closed The broad gate: the full suite, the repository-wide lint and the format check (contract rule 2) | answered: this work item's `trail/gate.md`, written by `agentic gate --record` only on a passing run, records the `Broad gate` command's run at `6f679289` against `7bf30352`; its pull request #1694's `lint` and `pytest` checks passed at the commit that merged |
| closed The reader on Windows. Git prints the top directory with `/` there, which `lib/routing.py#own_declarations` normalises, and `tests/lib/test_routing.py` `test_accepts_a_worktree_path_git_spells_otherwise_in_its_native_spelling` imitates that spelling on macOS. Phase 1 ran on macOS alone, `test_refuses_a_listing_from_a_git_that_exited_non_zero` skips on Windows, and no leg starts the command's `py -3` half | answered: the `tests` workflow's `pytest (ubuntu-latest, 3.12)` leg and its four `pytest (windows-latest, 3.12)` legs passed at #1694 with `tests/lib/test_routing.py` in the suite (read). The `py -3` half of the hook's command is started by no leg; it would decide whether the hook starts on a Windows machine with no `python3`, and no issue, failed run or design rests on it |
| closed Whether `cwd` in the harness's `PreToolUse` payload follows a session's `cd` into a linked worktree, which decides whether an orchestrator working there through its shell is refused; no case runs the harness | a measurement no record asks for: the answer would decide whether an orchestrator working in a linked worktree through its shell is refused; no issue, failed run or design rests on it |

## Not done

`frame/questions.md` Q1 stays open for the owner, and the phase built on its default: a session whose calls are made from the main checkout while it builds a work item in a linked worktree is no longer refused for that work item, and is refused for the run whose branch the main checkout has checked out.
