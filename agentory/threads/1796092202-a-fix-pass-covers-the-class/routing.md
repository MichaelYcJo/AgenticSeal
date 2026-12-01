# Routing: 1796092202-a-fix-pass-covers-the-class

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1721-1724-a-fix-pass-fixes-the-coordinate-and-not-the-class |

Answered 2026-12-01 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-12-01, for the request naming the milestones of #1705, #1703 and #1721, and answered question 3 with *merge into the release branch*. On the same day the owner put #1724 into #1721's milestone, to be framed with it, and asked that framers run on Fable and that work run in parallel where it can. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **One work item for two issues:** #1721 and #1724 both ask a fix pass to cover a class and not a coordinate, and both rewrite `skills/implement/fix-pass.md`; as two work items each round of one would read the other's rewrite of the same section, as *Under agentic* weighs a split.
- **Planning, framer:** both issues leave design choices open, and #1724 adds a line a check reads to the round record, which is a change to a gate.
- **Implementation, crafter:** the build rewrites a skill file, the review texts and a reader of the round record, so it goes to a crafter to keep what the orchestrator holds small.
- **Review, through the review chain:** the change rewrites what every fix pass and round acts on and what a check reads, so a defect shows as runs a later release misreads, not only as a failing suite.
- **Automation, yes:** under `agentic` the orchestrator writes `yes` for every item, as `skills/implement/orchestration.md` *Under agentic* states.
- **Destination, open the pull request:** nothing in the issues or the owner's words asks for the branch back.
- **Merge, the orchestrator:** the owner delegated the merge into the release branch for this request in the batch before the first edit.

The base is the release branch, which carries no version number; the version moves at the release (`CONTRIBUTING.md`), so this work item leaves the version alone. The frame is drawn on the texts #1703's work item leaves, read on its branch, and the build starts once that item has merged into the release branch, which this branch then takes in.
