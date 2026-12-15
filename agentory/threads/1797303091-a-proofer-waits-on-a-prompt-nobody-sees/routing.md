# Routing: 1797303091-a-proofer-waits-on-a-prompt-nobody-sees

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1982-a-proofer-waits-on-a-prompt-nobody-sees |

Answered 2026-12-15 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-15 for the milestone titled `release: 0.60.1`, which holds #1978, #1979, #1980, #1981, #1982, #1983, #1985, #1986 and #1987. The owner chose a Fable framer for #1985 and Opus framers for the other items. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Opus: #1982 names a symptom, a background agent waiting on a read of a saved output outside the repository, and asks which paths an agent reads and whether the agents' texts keep the read inside what it may read. More than one approach meets it (a text rule, a hook, a setting), and they differ in what a run sees.
- **Implementation `crafter`**: the nine items of the milestone run side by side, so no build fits beside the run the orchestrator holds; a crafter builds each phase of the frame, as the **Implementation** bullet weighs it.
- **Review `through the review chain`**: the change alters text an agent or a check reads, or a script, so the issue does not fix the change and it is not small by *A small change*. The item takes one review; where the frame's `## Removes` removes, moves or narrows an existing test, it keeps the default of three, as the paragraph opening **A route is raised when the work outgrows it** states.
- **Merge order**: the items of the release merge in the order their plans' *Overlap with the release* sections state, as `skills/implement/merge-order.md` gives it.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
