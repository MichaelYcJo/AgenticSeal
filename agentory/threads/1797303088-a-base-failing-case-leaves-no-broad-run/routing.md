# Routing: 1797303088-a-base-failing-case-leaves-no-broad-run

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1985-a-base-failing-case-leaves-no-broad-run |

Answered 2026-12-15 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-15 for the milestone titled `release: 0.60.1`, which holds #1978, #1979, #1980, #1981, #1982, #1983, #1985, #1986 and #1987. The owner chose a Fable framer for #1985 and Opus framers for the other items. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Fable, by the owner's answer in the batch: #1985 asks what the broad run's record states for a case that fails at the audited commit and at the base, how the gate shows the base's failure, and how the inspector reads that record against the row *No inspection without the broad run* of `skills/core/SKILL.md`. More than one approach meets its words (run the case at the base, or read an earlier record), and they differ in what the inspector clears and what reaches the base.
- **Implementation `crafter`**: the nine items of the milestone run side by side, so no build fits beside the run the orchestrator holds; a crafter builds each phase of the frame, as the **Implementation** bullet weighs it.
- **Review `through the review chain`**: the change alters text an agent or a check reads, or a script, so the issue does not fix the change and it is not small by *A small change*. The item takes one review; where the frame's `## Removes` removes, moves or narrows an existing test, it keeps the default of three, as the paragraph opening **A route is raised when the work outgrows it** states.
- **Merge order**: the items of the release merge in the order their plans' *Overlap with the release* sections state, as `skills/implement/merge-order.md` gives it.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
