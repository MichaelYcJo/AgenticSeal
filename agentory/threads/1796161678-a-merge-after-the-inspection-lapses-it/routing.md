# Routing: 1796161678-a-merge-after-the-inspection-lapses-it

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1709-a-merge-after-the-inspection-still-reads-cleared |

Answered 2026-12-02 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-12-02, for a request naming milestone 135 *what reaches the release branch is what a party read* (#1731, #1709, #1692), and answered question 3 with `merge into the release branch`. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the issue leaves open where the read of a merge's resolution lives, inside `skills/code-review/scripts/chain_check.py#follows`, which every arm that reads a "nothing after it" condition shares, or in the inspection arm alone.
- **Implementation, crafter:** the change is a check script's behaviour with its cases, and this session orchestrates three work items side by side.
- **Review, through the review chain:** the change alters a gate's verdict and what `agentic pr-merge` refuses, so it is not small by *A small change*.
- **Automation, yes:** every item under `agentic` writes `yes`.
- **Merge, the orchestrator:** the owner's answer to question 3.
- **Destination, open the pull request:** nothing in the issue or the batch asks for the branch back.

The milestone's other work items are #1731 and #1692. The version moves at the end of the release, in a pull request of its own, as the owner's batch answer asked, so no work item of the milestone carries the move.
