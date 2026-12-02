# Routing: 1796181342-the-pr-body-copies-what-the-thread-holds

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1743-1771-a-pr-body-is-reviewed-like-a-record |

Answered 2026-12-02 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-12-02, for a request naming the goal milestone 140 *the frame, the build and the pull request body meet without a fold or a round spent on the seam* (#1750, then #1743 with #1771, then #1734), and answered question 3 with `merge into the release branch`. In the same batch the owner approved the release's number 0.47.1, the opening of the milestone `release: 0.47.1` that holds the four issues, and a run that ends at the release pull request into `main`, whose merge stays the owner's. For #1743's open decision the owner asked for the orchestrator's recommendation; the orchestrator recommended option 2 with the inspector still reading the records, said the run would take it unless the owner chose otherwise before this work item started, and no other choice came, so the run builds it as a default, recorded in the issue's comment of 2026-12-02. The milestone's description makes #1743 and #1771 one branch of work. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the work changes what `pr.md` holds, when it is written and who reads it, which `skills/code-review/orchestration.md`, `skills/implement/orchestration.md`, `skills/implement/SKILL.md`, `skills/commit-pr-convention/SKILL.md`, `docs/layout/the-record-layout.md` and `skills/code-review/scripts/pr_body.py` each state, and leaves open how `agentic pr-body` finds a gate change and what it copies.
- **Implementation, crafter:** the change spans a script, its cases and texts several parties read, and the orchestrator keeps what it holds small by sending the build to a crafter.
- **Review, through the review chain:** the change alters a script a check reads and text every orchestrator acts on, so it is not small by *A small change*.
- **Automation, yes:** every item under `agentic` writes `yes`.
- **Merge, the orchestrator:** the owner's answer to question 3.
- **Destination, open the pull request:** nothing in the issues or the batch asks for the branch back.

The release's other work items are #1750, merged into the release branch before this item started, and #1734 after this one. The version moves at the end of the release, in a pull request of its own, as the owner's batch answer asked, so no work item of the release carries the move.
