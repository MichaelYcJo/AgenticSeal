# Routing: 1796088913-a-round-reads-the-plans-promises

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1703-a-round-compares-the-code-with-the-frames-sentences |

Answered 2026-12-01 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-12-01, for the request naming the milestones of #1705, #1703 and #1721, and answered question 3 with *merge into the release branch*. On the same day the owner asked that the framer run on Fable. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the work rewrites, as a whole, a rule `agents/proofer.md` and several files of `skills/code-review/` state, and the issue leaves open what *Who keeps the acted-on records current* says while the fold rule it would point at has not shipped.
- **Implementation, crafter:** the build rewrites an agent definition and several skill files, so it goes to a crafter to keep what the orchestrator holds small.
- **Review, through the review chain:** the change rewrites the text every review round acts on, and a defect in it shows as rounds a later run misreads, not as a failing suite.
- **Automation, yes:** under `agentic` the orchestrator writes `yes` for every item, as `skills/implement/orchestration.md` *Under agentic* states.
- **Destination, open the pull request:** nothing in the issue or the owner's words asks for the branch back.
- **Merge, the orchestrator:** the owner delegated the merge into the release branch for this request in the batch before the first edit.

The base is the release branch, which carries no version number; the version moves at the release (`CONTRIBUTING.md`), so this work item leaves the version alone. The release's other work items are #1705 and #1721; the order they merge in is stated by each plan's *Overlap with the release*, as `skills/implement/merge-order.md` gives.
