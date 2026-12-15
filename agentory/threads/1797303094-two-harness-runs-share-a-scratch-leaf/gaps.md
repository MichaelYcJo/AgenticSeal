# Closing memo: two harness runs share a scratch leaf (#1980)

## Not verified

| Item | Who must answer |
|---|---|
| The run on the real path of `frame/plan.md` *Phases*, phase 1: two `claude -p` sessions started by `run.sh` from a copy of the folder inside the orchestrator's own scratchpad each print a scratchpad under their run's `tmp/`, the second listing names no `here.txt`, each `exit` file reads `exit 0`, and each transcript stands under the Claude Code projects directory by its session id (S3, S7). It also answers `frame/questions.md` Q1, whether `CLAUDE_CODE_TMPDIR` moves the scratchpad of a session that starts inside another's. No case here reached it: the cases run a stand-in `claude`, which holds only that the variable is set | the orchestrator, which takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives it and closes this row |
| The suite, the lint and the format check over the whole tree, and the typecheck: this phase ran its own test file and the one test file that reads the changed record, `ruff check .`, `ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check` | the orchestrator, which runs the broad gate once the build and the review rounds have ended |

## Not done

- `lean.sh` logs `exit 0` for a step whose session failed, since `$?` in its `steps.log` line is read after `$(date ...)` ran. It stood so before this work; the work changes no log, so the line and any case on a failed step's logged status are left. A later work item that wants the status logged writes the line to read `$?` first.
