# Routing: 1796161679-a-re-cleared-work-item-says-so

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1692-a-re-cleared-work-item-shows-no-stamp |

Answered 2026-12-02 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-12-02, for a request naming milestone 135 *what reaches the release branch is what a party read* (#1731, #1709, #1692), and answered question 3 with `merge into the release branch`. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the issue's second *Done when* item leaves a choice open: the stamp names the head the pull request opens on, or says that a later inspection cleared again at which head. The rule *once per work item* is stated in `docs/checks/the-stamp.md`, `skills/verify/SKILL.md` and `skills/verify/scripts/stamp.py`, more than one document.
- **Implementation, crafter:** the change is a script's output with its cases, and this session orchestrates three work items side by side.
- **Review, through the review chain:** the change alters what a command prints and what the stamp a person sees names, so it is not small by *A small change*.
- **Automation, yes:** every item under `agentic` writes `yes`.
- **Merge, the orchestrator:** the owner's answer to question 3.
- **Destination, open the pull request:** nothing in the issue or the batch asks for the branch back.

The milestone's other work items are #1731 and #1709. The version moves at the end of the release, in a pull request of its own, as the owner's batch answer asked, so no work item of the milestone carries the move.
