# Routing: 1796702511-a-clone-reaches-the-worktrees-dependencies

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1883-a-clone-reaches-the-worktrees-dependencies |

Answered 2026-12-08 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-08, for every issue of the milestone now titled `release: 0.53.0`. The owner approved that number on 2026-12-08, and it stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1883 leaves a design choice open between two answers. One is that a party taking a clone reaches the dependencies of the worktree it was spawned from, with no install per clone. The other is that the contract states why each clone installs its own. The choice changes contract rule 22, which agents read, and the texts that cite it. The framer runs on Opus, the default for a framer.
- **Implementation `crafter`**: the change spans the contract and possibly a helper and its cases. The orchestrator does not build it while it holds the run of seven work items.
- **Review `through the review chain`**: the change alters a rule of the contract that every agent reads, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. It runs beside the release's other items, and the plans' *Overlap with the release* states the merge order. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
