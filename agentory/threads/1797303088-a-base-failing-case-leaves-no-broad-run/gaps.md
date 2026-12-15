# Closing memo: 1797303088-a-base-failing-case-leaves-no-broad-run

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate of the whole repository (the full suite, the repository-wide lint and the typecheck) over the branch after phase 3: each phase ran the suites of the files it touched, `tests/text`, `tests/behaviour`, and for phase 1 `tests/skills` and `tests/lib` once, and the lint, format, layout and rules checks | the orchestrator, by `agentic gate`, per `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The run for the first half of the issue's *Done when* item: the inspector's verdict over a work item whose run block holds an `on-base:` line and over one whose block holds an `on-base-by-hand:` line. It spawns an agent, so no crafter takes it, and the inspector's step 5 and `skills/verify/failing-on-base.md` read each line only in a session whose plugin directory is a clone of the branch | the orchestrator, from a session whose plugin directory is a clone of the branch, per `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| `frame/questions.md` Q1: whether a command the gate cannot measure may be cleared on runs an agent took by hand. Phase 1 built the default, `By hand` (`--on-base-by-hand` and the `on-base-by-hand:` line) | a person, who can overturn it in one later change |

## Not done

Nothing of the frame's *Scope* is left. The `Broad gate` key's command order (`templates/setup/config.md` *What the gate reads when a test fails*) and the reading of a part after the runner are stated, and no script reads that part: it is the inspector's reading, as the frame has it.
