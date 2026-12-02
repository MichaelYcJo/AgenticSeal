# Closing memo: the pr body copies what the thread holds

## Not verified

| Item | Who must answer |
|---|---|
| S7 at the pull request: that the body arm of the pull request check, which runs on GitHub's runner with its event payload, accepts a body that holds the two frame sections and refuses one that lacks them. Phase 1's runs read the same function through `agentic pr-body --check` on the build's machine and through `chain_check.py`'s cases, and a runner is a platform that machine lacks | the orchestrator, who takes `agentic pr-wait <N>` at this work item's own pull request and closes the row, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| The broad gate: the full suite, the repository-wide lint and the typecheck. Phase 1 ran the narrow set of `frame/plan.md` *Phases* row 1 and nothing wider | the orchestrator, by contract rule 2 |
| Platforms other than the build's machine. The runs were taken on macOS (Darwin 25.5.0) with one interpreter. The copy reads two files the way the command reads its other records and inspects no process, so a platform difference is not expected, and it is not run | the orchestrator, who reads the pull request's checks on the other platforms |
| How GitHub renders the two new sections above the fold. The refusals that protect the fold's end (a `details` tag, an opener of a comment or a fence that its file does not close) are cases; the page itself was not rendered | the orchestrator, who reads the body of this work item's pull request once it is open |

## Not done

Nothing of phase 1's *Delivers* is left. `frame/design.md` *Scope* items 4 to 8 and the text cases of item 10 are phase 2's, and no text under `skills/`, `agents/`, `templates/` or `docs/` was edited here. The inspector eval suite (S15) spawns an agent and is phase 2's, taken by the orchestrator.
