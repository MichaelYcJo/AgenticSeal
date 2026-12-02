# Routing: 1796189415-a-crafter-pays-for-the-files-it-reads

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/1751-a-crafter-pays-for-the-size-of-the-files-it-reads |

Answered 2026-12-02 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-12-02, for a request naming the goal milestone 141 *a run's cost follows its change, not the size of the files it reads* (#1751, then #1605), and answered question 3 with `merge into the release branch`. In the same batch the owner approved the release's number 0.47.2, the opening of the milestone `release: 0.47.2` that holds the two issues, and a run that ends at the release pull request into `main`, whose merge stays the owner's. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the issue leaves open which of its four options the work takes, and says the frame weighs how.
- **Implementation, crafter:** a split of the gate's module and its test module by subject, if the frame takes it, moves thousands of lines, a diff large enough to threaten what the orchestrator still has to hold (`docs/running/the-agent-set.md` *What a spawn costs*).
- **Review, through the review chain:** every option the issue names changes source, a document an agent reads or a line a person reads, in more than one file, so the change is not small by *A small change*.
- **Automation, yes:** every item under `agentic` writes `yes`.
- **Merge, the orchestrator:** the owner's answer to question 3.
- **Destination, open the pull request:** nothing in the issue or the batch asks for the branch back.

This work item's pull request took `feat:` (`frame/questions.md` Q2), so the release's commit subjects read 0.48.0, and on 2026-12-02 the owner left the choice to the orchestrator, which took the item into the release and renamed the milestone `release: 0.48.0`. The release's other work item is #1605, framed after this item merges. The version moves at the end of the release, in a pull request of its own, as the previous release's run did, so no work item of the release carries the move.
