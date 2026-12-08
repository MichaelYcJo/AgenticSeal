# Routing: 1796769424-pr-wait-ends-at-a-job-no-runner-took

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1906-pr-wait-ends-at-a-job-no-runner-took |

Answered 2026-12-09 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-09, for every issue of the milestone titled `release: 0.54.0`. The owner approved that number on 2026-12-09, and it stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1906 leaves design choices open: how `agentic pr-wait` tells a job GitHub cancelled for want of a runner from one a person stopped, where a repository sets how long such a job reads as pending, and what the wait answers when no rerun starts. In the same batch, the owner approved a framer on Fable for this item.
- **Implementation `crafter`**: the change spans `agentic pr-wait`, a setting a repository reads, and their cases, which is more than the orchestrator should build while it holds the run of six work items.
- **Review `through the review chain`**: the change alters a command's verdict that `agentic pr-merge` acts on, and adds a setting another repository reads, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. No other item of the release changes `agentic pr-wait`, so it runs beside them. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
