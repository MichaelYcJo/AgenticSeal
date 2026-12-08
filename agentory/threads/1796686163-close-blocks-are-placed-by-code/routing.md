# Routing: 1796686163-close-blocks-are-placed-by-code

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1867-close-blocks-are-placed-by-code |

Answered 2026-12-08 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-08, for every issue of the milestone `release: 0.51.6`; the release number was approved by the owner on 2026-12-08 and stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1867 leaves a design choice open, whether the fix pass hands its close blocks back and code places them or a script places them from the hand-back, and the rule it changes, how a fix pass writes its close blocks, is stated in more than one document (`skills/implement/fix-pass.md`, the crafter's definition, the round record's form read by `chain_check.py`).
- **Implementation `crafter`**: the change spans a script, the fix pass's texts and their cases, too large for the orchestrator to build while it holds the run of five work items.
- **Review `through the review chain`**: the change alters a format another program reads, the close block of a round record that `chain_check.py` parses, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The milestone's description orders this work item first among the release's work items, because every later item's fix passes write close blocks the way it settles. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
