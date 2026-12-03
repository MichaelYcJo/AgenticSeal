# Closing memo: 1796257577-a-printed-value-carries-no-workflow-command

## Not verified

| Item | Who must answer |
|---|---|
| S14: that GitHub's hosted runner leaves a command inside the stop unread, and shows a queued `%25` as `%`. The probe job `stop-probe` of `.github/workflows/test.yml` is committed and has not run: it needs the branch pushed and `gh workflow run test.yml --ref <this branch>`, then the annotations of its check run read against S14 | the orchestrator, who takes the run and closes the row (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The wrapper on the Windows legs, run as `python lib/stop_commands.py`. Phase 1 wraps no step, so no leg runs it before phase 2 | the orchestrator, at the pull request's `tests` run after phase 2 |
| The full suite, the repository-wide lint and format, and the typecheck, at HEAD | the orchestrator, at the broad gate (contract rule 2) |

## Not done

Nothing is within reach and left. Phase 1's choices and its one gap of the frame are in `trail/phases/phase-1.md` under `## What this phase found`. *Scope* item 9 and the removal it names wait for phase 2, where the plan puts them.
