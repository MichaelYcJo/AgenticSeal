# Routing: 1796702512-pr-body-composes-the-quote-lines

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/1888-pr-body-composes-the-quote-lines |

Answered 2026-12-08 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-08, for every issue of the milestone now titled `release: 0.53.0`. The owner approved that number on 2026-12-08, and it stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1888 leaves design choices open. The owner fixed the direction on 2026-12-08: the pull request body is a report written once the inspector has cleared the work, and no inspection is withheld on it. The frame still has to decide which lines `agentic pr-body` composes from the rows, what stays hand-written in `pr.md`, and how the inspection arm lets a `pr.md` committed after a `cleared` verdict follow it. The change reaches the core's invariant row *No pull request without a cleared inspection*, which more than one document states. In the same batch, the owner approved a framer on Fable for this item.
- **Implementation `crafter`**: the change spans `agentic pr-body`, the inspection arm of `skills/code-review/scripts/chain_check.py`, `agents/inspector.md` and the orchestration texts. That is too large for the orchestrator to build while it holds the run of seven work items.
- **Review `through the review chain`**: the change alters a gate's verdict and an agent's instructions, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The milestone's description orders this item after #1884 and #1885, since all three change `chain_check.py`, and after #1879, since both change step 2 of `skills/implement/orchestration.md`. The plans' *Overlap with the release* states the merge order. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
