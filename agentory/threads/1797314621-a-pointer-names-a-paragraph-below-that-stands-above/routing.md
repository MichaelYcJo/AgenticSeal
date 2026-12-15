# Routing: 1797314621-a-pointer-names-a-paragraph-below-that-stands-above

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | the session |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | docs/1999-a-pointer-names-a-paragraph-below-that-stands-above |

Answered 2026-12-15 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-15 for the milestone titled `release: 0.60.2`, which holds #2000 and #1999. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **A work item, not `direct`**: `templates/setup/config.md` is text agents read; `skills/agent-contract/SKILL.md` rule 11 and `agents/proofer.md` cite its sections.
- **Planning `the session`**: #1999 fixes the change, naming the sentence in `templates/setup/config.md` *What the gate reads when a test fails* and what stands after: it points to the paragraph where it stands. The orchestrator draws the frame itself, since a crafter builds from a frame (the row *`crafter` building with no frame*).
- **Implementation `crafter`**, Sonnet: the two items of the milestone run side by side, and the owner's standing correction of 2026-12-03 sends a build to a Sonnet crafter rather than the orchestrator. The tree's default for a build the orchestrator can hold is `the session`; this row departs from it on the owner's correction.
- **Review `through the review chain`**: no test holds a pointer between paragraphs, so the first judged clause of *A small change* does not hold and the change does not go `straight to the PR`. The item takes one review; the frame's `## Removes` removes no test.
- **Merge order**: no plan orders this item against #2000's, so each merges once cleared, as `skills/implement/merge-order.md` gives it.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
