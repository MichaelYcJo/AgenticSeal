# Routing: 1796689008-the-path-marks-what-a-lapsed-inspection-owes

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1856-the-path-marks-what-a-lapsed-inspection-owes |

Answered 2026-12-08 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-08, for every issue of the milestone `release: 0.51.6`; the release number was approved by the owner on 2026-12-08 and stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1856 leaves a design choice open, whether the drawing after a lapsed `cleared` verdict marks the step owed next or keeps `end` on grounds, and what is owed depends on what `chain_check.py` reads as lapsed, which the frame has to state.
- **Implementation `crafter`**: the change spans `skills/code-review/scripts/run_path.py`, the reading of a lapsed inspection and their cases, too large for the orchestrator to build while it holds the run of five work items.
- **Review `through the review chain`**: the change alters what `agentic path` draws, which `agentic pr-body` places in a pull request's body and a person acts on, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The milestone's description orders #1856 before #1857, since both change `skills/code-review/scripts/run_path.py`. The owner asked on 2026-12-08 that this item start beside the release's other work items once that was possible. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
