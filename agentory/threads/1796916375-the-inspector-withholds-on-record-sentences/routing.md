# Routing: 1796916375-the-inspector-withholds-on-record-sentences

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter (raised 2026-12-11 from the session) |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/1925-the-inspector-withholds-on-record-sentences |

Answered 2026-12-11 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-10 for the milestone titled `release: 0.57.0`. On 2026-12-11 the owner rearranged the milestones: `release: 0.57.0` now holds #1939, #1938 and #1925, so that the records and the inspector that reads them are redesigned together and first, and `release: 0.58.0` holds #1926. The owner agreed that it runs as the batch answered (`agentic`, merge into the release branch, Fable framers for a core design), with #1938 and #1925 framed side by side with #1939. The owner also moved every measurement these issues ask for inside their own run to #1940, the one benchmark after them. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Fable: #1925 asks for a reading of the inspector's record over released work items, and then for a choice of what of the inspector stays, what goes to a script, and whether the step folds into the last round, which may change an invariant of `skills/core/SKILL.md`. More than one approach meets its words, and they differ in what reaches the base.
- **Implementation `the session`**: the change is the inspector's definition, the texts and scripts it reads and the cases that pin them; the orchestrator builds it where the frame's phases fit beside the run, and raises the route to `crafter` where they do not.
- **Review `through the review chain`**: the change alters the last party before a pull request, across more than one file, so it is not small by `skills/implement/orchestration.md` *A small change*. Where the frame removes, moves or narrows an existing test, the item keeps the default of three finding rounds; otherwise it takes one review.
- **The measurement of *Done when***: the benchmark that reports the step's cost against what it caught runs in #1940, by the owner's decision of 2026-12-11.
- **Merge order**: #1939 and #1938 are framed side by side with this item; the order the three merge in is the one their plans' *Overlap with the release* sections state, as `skills/implement/merge-order.md` gives it.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
