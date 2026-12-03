# Closing memo: 1796255375-two-values-files-of-one-moment

## Not verified

| Item | Who must answer |
|---|---|
| closed The Windows leg's first-attempt pass (`frame/design.md` A7): each `pytest (windows-latest, 3.12, --splits 4 --group <N>, ...)` job of a `tests` run on the pushed branch passes on its first attempt, the case `test_a_stamps_file_named_for_the_commit_is_no_note_for_it` among them. The build's machine is not Windows | the orchestrator, who pushes the branch, runs `gh workflow run test.yml --ref <branch>`, and closes this row with the command, the run's id and the commit (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*); answered by the orchestrator: `gh workflow run test.yml --ref fix/1778-two-values-files-of-one-moment-lose-their-order`, run 47000173719 at `af862309d`, attempt 1 of the run. Each of the four `pytest (windows-latest, 3.12, --splits 4 --group <N>, ...)` jobs passed on that attempt, and every other job of the run passed with them except `release-report`, which was skipped, since its `if:` reads `github.base_ref == 'main'` (`.github/workflows/test.yml`). Group 4 ran `tests/skills/test_stamp.py`, as its log's durations name the module's cases, and printed `1973 passed, 4 skipped` (`gh run view --job 143890335246 --log`, read 2026-12-03) |
| closed The full suite, the repository-wide lint and the format check (the broad gate, contract rule 2) | the orchestrator; answered by `agentic gate --base origin/release/next --record agentory/threads/1796255375-two-values-files-of-one-moment` at `999407b28`, which passed with 6400 passed and 16 skipped and wrote `trail/gate.md` |

## Not done

- Two writers at one clock value in one clone can still take one moment (`frame/design.md` A5). The frame states this as an accepted limit and weighs the lock in `frame/plan.md` *Alternatives considered*.
