# Routing: 1796702509-a-failed-git-in-follows-is-not-read

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1885-a-failed-git-in-follows-is-not-read |

Answered 2026-12-08 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-08, for every issue of the milestone now titled `release: 0.53.0`. The owner approved that number on 2026-12-08, and it stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1885 leaves a design choice open. `skills/code-review/scripts/chain_check.py#follows` has to report "not read", and each of its readers answers that in its own way: the inspection arm, `agentic pr-body`'s inspection mark, the `AskUserQuestion` hook and `agentic path`. What each reader answers is for the frame to state. The framer runs on Opus, the default for a framer.
- **Implementation `crafter`**: the change spans `follows` and its readers in several scripts. That is too large for the orchestrator to build while it holds the run of seven work items.
- **Review `through the review chain`**: the change alters what a gate, a hook and a command answer, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The milestone's description orders this item after #1884, since both change `chain_check.py`, and the plans' *Overlap with the release* states the merge order. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
