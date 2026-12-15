# Closing memo: two harness runs share a scratch leaf (#1980)

## Not verified

| Item | Who must answer |
|---|---|
| closed the run on the real path of `frame/plan.md` *Phases*, phase 1 | the orchestrator's run of 2026-12-15 answered `frame/questions.md` Q1 `it does not` (`frame/design.md` *Grounding* G12); phase 1's scripts put each session's own directories under its run's `tmp/` and not its scratchpad |
| The run on the real path of `frame/plan.md` *Phases*, phase 2: the folder copied inside a scratchpad is refused (`p1/exit` reads `exit 2`, `p1/run.err` holds H3's line, `p1/run.json` is empty, `p1/tmp` does not stand), and two runs of `run.sh` from a folder outside every scratchpad, each spawning one `agentic:proofer` that makes its scratch directory by contract rule 17, put each directory under its own `p<N>/tmp/` with the second leaf unsuffixed (S9, S11). It answers `frame/questions.md` Q2 and holds the issue's *Done when*. No case here reached it: the cases run a stand-in `claude`, which holds only that the refusal fires and that the variable is set | the orchestrator, which takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives it and closes this row, since it spawns agents |
| The suite, the lint and the format check over the whole tree, and the typecheck: phase 2 ran its own test file and the one test file that reads the changed record, `ruff check .`, `ruff format --check .`, `bin/agentic layout --check tests` and `bin/agentic rules --check` | the orchestrator, which runs the broad gate once the build and the review rounds have ended |

## Not done

- `lean.sh` logs `exit 0` for a step whose session failed, since `$?` in its `steps.log` line is read after `$(date ...)` ran. It stood so before this work; the work changes no log, so the line and any case on a failed step's logged status are left. A later work item that wants the status logged writes the line to read `$?` first.
