# Closing memo: 1796255375-two-values-files-of-one-moment

## Not verified

| Item | Who must answer |
|---|---|
| The Windows leg's first-attempt pass (`frame/design.md` A7): each `pytest (windows-latest, 3.12, --splits 4 --group <N>, ...)` job of a `tests` run on the pushed branch passes on its first attempt, the case `test_a_stamps_file_named_for_the_commit_is_no_note_for_it` among them. The build's machine is not Windows | the orchestrator, who pushes the branch, runs `gh workflow run test.yml --ref <branch>`, and closes this row with the command, the run's id and the commit (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The full suite, the repository-wide lint and the format check (the broad gate, contract rule 2) | the orchestrator |

## Not done

- Two writers at one clock value in one clone can still take one moment (`frame/design.md` A5). The frame states this as an accepted limit and weighs the lock in `frame/plan.md` *Alternatives considered*.
