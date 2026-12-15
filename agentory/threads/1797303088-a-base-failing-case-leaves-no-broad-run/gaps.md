# Closing memo: 1797303088-a-base-failing-case-leaves-no-broad-run

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate of the whole repository (the full suite, the repository-wide lint and the typecheck) over the branch after phase 1: this phase ran the suites of the files it touched, `tests/text`, `tests/behaviour`, `tests/skills` and `tests/lib` once, and the lint, format, layout and rules checks | the orchestrator, by `agentic gate`, per `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| Phase 3's run for the first half of the issue's *Done when* item: the inspector's verdict over a work item whose run block holds an `on-base:` line and over one whose block holds an `on-base-by-hand:` line. The inspector's step 5 does not read either line yet | the orchestrator, from a session whose plugin directory is a clone of the branch, per `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| `frame/questions.md` Q1: whether a command the gate cannot measure may be cleared on runs an agent took by hand. Phase 1 built the default, `By hand` (`--on-base-by-hand` and the `on-base-by-hand:` line) | a person, who can overturn it in one later change |

## Not done

Phases 2 and 3 of `frame/plan.md` *Phases*: the body's naming of the files, the inspector's reading of the two lines and of a part of the command after the runner, the core's row, and the orchestrator's texts. Phase 1 changes no sentence of `skills/verify/orchestration.md`, `skills/code-review/gate-to-pull-request.md` or `agents/inspector.md`, which still state the earlier rule that a failed run appends no block, so those texts disagree with the gate until phase 3.
