# Routing: 1796347831-cases-read-a-section-through-the-shared-helper

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | test/1598-cases-cut-a-section-by-splitting-on-a-heading |

Answered 2026-12-04 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-04, in the one batch for the request that opened milestone `release: 0.50.3` (#1822, #1804, #1816, #1685, #1730 and #1598). The orchestrator ordered #1598 after #1730, since both could change `tests/skills/test_chain_check.py`; #1730 merged into the release branch before this item's first edit, and this branch starts from that tip. #1581, which the issue asks this work to wait for, is closed. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer.** The issue's sample search found 17 lines, and it asks that each case keep its assertion and that a case where the shared helper gives other text than the inline cut be named with why it still holds its fact. Which lines are in the class, which of them read a parser's result instead, and what each case then asserts are judgments the frame states before the build.
- **Implementation, crafter.** The build follows the frame case by case, and the orchestrator keeps no build in its own context.
- **Review, through the review chain.** The change rewrites cases across several test modules, so it is no small change by `skills/implement/orchestration.md` *A small change*: its counted clause fails.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
