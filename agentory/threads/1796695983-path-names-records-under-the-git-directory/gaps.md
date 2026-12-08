# Closing memo: 1796695983-path-names-records-under-the-git-directory

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the head of phase 1; only the narrow runs of phase 1's cell ran, and `bin/test tests/behaviour -q` ended with one failure, `test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which asks for this file | the orchestrator, `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, which runs the broad gate once the build ends |
| The Linux and Windows legs of `tests/skills/test_run_path.py`: the case of *Scope* item 2 builds a repository and a work item under its `.git`, and the build ran on macOS with git 2.50.1 | the orchestrator, from the pull request's CI run, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives it |

## Not done

Nothing of phase 1's *Delivers* cell is left. The other readers of `--show-toplevel` in the tree are out of *Scope* and were not searched.
