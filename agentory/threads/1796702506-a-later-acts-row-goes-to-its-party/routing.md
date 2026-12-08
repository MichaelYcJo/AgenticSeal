# Routing: 1796702506-a-later-acts-row-goes-to-its-party

| Axis | Answer |
|---|---|
| Review | straight to the PR |
| Destination | open the pull request |
| Planning | the session |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1879-a-later-acts-row-goes-to-its-party |

Answered 2026-12-08 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-08, for every issue of the milestone now titled `release: 0.53.0`. The owner approved that number on 2026-12-08, and it stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `the session`**: #1879 fixes the change at its coordinate, the sentence of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2 on a promise whose *Verified by* cell gives its run to a later act. It also names the text the sentence must agree with, `skills/code-review/SKILL.md` *A promise is read four ways*. No design choice is left open.
- **Implementation `crafter`**: the owner asked on 2026-12-03 that a small diff go to a Sonnet crafter rather than to the session.
- **Review `straight to the PR`**: the change is small by `skills/implement/orchestration.md` *A small change*. It changes one file outside its tests, by fewer than 50 lines. A text case that pins the new sentence fails with the change taken out. The sentence is a form no other program reads.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The milestone's description has this item merge before #1888's, since both change step 2 of `skills/implement/orchestration.md`. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
