# Routing: 1797253036-records-alone-commits-did-not-fall

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/1938-records-alone-commits-did-not-fall |

Answered 2026-12-14 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-14, and answered in the same batch that this issue's framer runs on Opus. The request is milestone 167, `release: 0.60.0`, which the owner created in that batch from #1940's measurement and into which #1938 was reopened. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1938 was reopened because the commits of records alone did not fall on #1940's three runs. Which parties' records still stand in commits of their own, and what changes that, is open, and the answers differ in the commits a run makes and in what each party reads.
- **Implementation `crafter`**: the request runs five work items side by side, #1968, #1969, #1970, #1938 and #1926, and the orchestrator holds their frames, rounds, broad runs and inspections beside each other. A build of each item beside that run is more than the orchestrator holds, which is the ground the **Implementation** bullet weighs.
- **Review `through the review chain`**, one review: the issue does not fix the change, as the **Planning** row says, so `straight to the PR` does not apply. The default of three applies where the diff turns out to refactor wiring or to remove, move or narrow an existing test.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the end of the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. The release holds the work items of #1968, #1969, #1970 and #1926 beside this one, so `skills/implement/merge-order.md` was opened: the items merge in the order their plans' *Overlap with the release* sections state.
