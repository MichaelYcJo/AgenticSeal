# Routing: 1797253034-a-change-that-removes-tests-is-routed-to-one-round

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1969-a-change-that-removes-tests-is-routed-to-one-round |

Answered 2026-12-14 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-14, and answered in the same batch that this issue's framer runs on Opus. The request is milestone 167, `release: 0.60.0`, which the owner created in that batch from #1940's measurement. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1969's *Done when* admits a route raised by the orchestrator's reading of `frame/design.md` `## Removes`, a script that reads the section, or a row of *Judgments of the run* that records why not. The designs differ in what refuses a run that keeps one round, which is a result a check or a person sees.
- **Implementation `crafter`**: the request runs five work items side by side, #1968, #1969, #1970, #1938 and #1926, and the orchestrator holds their frames, rounds, broad runs and inspections beside each other. A build of each item beside that run is more than the orchestrator holds, which is the ground the **Implementation** bullet weighs.
- **Review `through the review chain`**, one review: the issue does not fix the change, as the **Planning** row says, so `straight to the PR` does not apply. The default of three applies where the diff turns out to refactor wiring or to remove, move or narrow an existing test.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the end of the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. The release holds the work items of #1968, #1970, #1938 and #1926 beside this one, so `skills/implement/merge-order.md` was opened: the items merge in the order their plans' *Overlap with the release* sections state.
