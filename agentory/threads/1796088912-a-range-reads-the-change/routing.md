# Routing: 1796088912-a-range-reads-the-change

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1705-a-range-widens-a-hunk-to-its-whole-unit |

Answered 2026-12-01 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-12-01, for the request naming the milestones of #1705, #1703 and #1721, and answered question 3 with *merge into the release branch*. On the same day the owner asked that the framer run on Fable. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the issue leaves a design choice open, a cap on the context against a diff driver, and the texts that tell a crafter or a proofer what the range holds are rewritten with it.
- **Implementation, crafter:** the build changes `agentic range` and every text that states what it prints, and the run measures how often a build folds a frame written by the framer of #1702 and #1712, which needs a crafter's hand-backs to count.
- **Review, through the review chain:** the range is what every crafter and round reads, so a defect in it shows as agents that read too little or too much in a later run, not as a failing suite.
- **Automation, yes:** under `agentic` the orchestrator writes `yes` for every item, as `skills/implement/orchestration.md` *Under agentic* states.
- **Destination, open the pull request:** nothing in the issue or the owner's words asks for the branch back.
- **Merge, the orchestrator:** the owner delegated the merge into the release branch for this request in the batch before the first edit.

The base is the release branch, which carries no version number; the version moves at the release (`CONTRIBUTING.md`), so this work item leaves the version alone. The release's other work items are #1703 and #1721; the order they merge in is stated by each plan's *Overlap with the release*, as `skills/implement/merge-order.md` gives.
