### Fixed

- **A run no longer misses the end of an orchestrator's file it prints to follow (#2155).** The shell shows 30,000 bytes of one command's output and saves a longer one to a file, and the orchestrator's two `orchestration.md` files and `gate-to-pull-request.md` were past that size. Each is now cut at the step that opens each part, and each part is printed whole in a call of its own.
  - `skills/implement/orchestration.md` keeps the order inside a ticket. The start of a run stands in `skills/implement/start-of-a-run.md`, and the reports and lessons in `skills/implement/reports-and-lessons.md`.
  - `skills/code-review/orchestration.md` keeps the phase and the fix pass. The rounds stand in `skills/code-review/the-rounds.md`, and the dispatch with the pull request's opening in `skills/code-review/dispatch-and-opening.md`.
  - `skills/code-review/gate-to-pull-request.md` is gone. Its steps stand in `skills/code-review/preflight.md`, `skills/code-review/after-the-inspection.md` and `skills/code-review/open-pull-request.md`. A text of your own that cites the old path cites a file the plugin no longer holds.

### Changed

- **What only a repository that takes its own broad run needs stands in `skills/code-review/broad-run.md`.** The orchestrator opens it where `Test runner` reads `local` or is absent. A repository whose key names a check reaches the open pull request without it.
- **`skills/implement/SKILL.md` and `skills/code-review/SKILL.md` say at their top which part the orchestrator opens at which step.** Both stay whole, since other agents open their parts by heading. `skills/settle/SKILL.md` is also longer than the bound and is not changed, because a person starts it by its own skill call.
- **The reasons for the shape of the routing question stand in `docs/running/the-routing-declaration.md`.** `skills/implement/routing-question.md`, which the orchestrator opens to ask the question, holds what it does.
- **The order inside a ticket now has the orchestrator measure the run.** Once the pull request is open and the work item's last segment has handed back, it opens `skills/verify/orchestration.md` *Measure the run, and feed the flow log* and posts the reading.
- **A token table the orchestrator writes by hand, such as one on an issue, holds a row for the orchestrator itself.** The row carries the figures `agentic cost --work-item` prints for it.

### Added

- A case in this repository's suite fails a supporting file under `skills/` that is past 30,000 bytes, and a `SKILL.md` past it beside an `orchestration.md` whose opening does not say which part is opened at which step.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-25 | The orchestrator's long files are cut at the step that opens each part, and it prints each in a call of its own | the shell showed part of a file and the run did not come back for the rest | https://github.com/MichaelYcJo/AgenticSeal/issues/2155 |
| 2026-12-25 | The two `SKILL.md` files past the bound say which part the orchestrator opens at which step | the orchestrator opens them too, and other agents need them whole | https://github.com/MichaelYcJo/AgenticSeal/issues/2155 |
| 2026-12-25 | The order inside a ticket has the orchestrator open the measurement section and measure the run | no step of the order named it, so a run could end unmeasured | https://github.com/MichaelYcJo/AgenticSeal/issues/2155 |
| 2026-12-25 | A posted token table holds the orchestrator's row | a table written by hand left the orchestrating session out | https://github.com/MichaelYcJo/AgenticSeal/issues/2155 |
