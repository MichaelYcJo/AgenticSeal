# Routing: 1797303089-the-inspector-withholds-before-the-gate-ends

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/1983-the-inspector-withholds-before-the-gate-ends |

Answered 2026-12-15 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-15 for the milestone titled `release: 0.60.1`, which holds #1978, #1979, #1980, #1981, #1982, #1983, #1985, #1986 and #1987. The owner chose a Fable framer for #1985 and Opus framers for the other items. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Opus: #1983 asks whether the inspector waits for the gate's record or the orchestrator starts it after the gate. The two differ in the minutes a run spends and in which party's text changes, so the issue leaves a design choice open.
- **Implementation `crafter`**: the nine items of the milestone run side by side, so no build fits beside the run the orchestrator holds; a crafter builds each phase of the frame, as the **Implementation** bullet weighs it.
- **Review `through the review chain`**: the change alters text an agent or a check reads, or a script, so the issue does not fix the change and it is not small by *A small change*. The item takes one review; where the frame's `## Removes` removes, moves or narrows an existing test, it keeps the default of three, as the paragraph opening **A route is raised when the work outgrows it** states.
- **Overlap with #1985**: #1985 changes the same texts, `skills/code-review/gate-to-pull-request.md` and step 5 of `agents/inspector.md`; the milestone's description orders #1985 first, and the two plans' *Overlap with the release* sections give the order, as `skills/implement/merge-order.md` states.
- **Merge order**: the items of the release merge in the order their plans' *Overlap with the release* sections state, as `skills/implement/merge-order.md` gives it.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
