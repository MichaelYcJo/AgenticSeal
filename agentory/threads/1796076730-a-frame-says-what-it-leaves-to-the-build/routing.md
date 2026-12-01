# Routing: 1796076730-a-frame-says-what-it-leaves-to-the-build

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1712-a-frames-silence-reads-two-ways |

Answered 2026-12-01 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-11-30, for the request naming the milestone *a run waits on a person only where its act cannot be taken back*, and on 2026-12-01 asked that #1712 ship in that release beside #1702. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the issue gives the guide, but where the fixed and free lists, the handovers and the grounding of each structural assumption stand among `agents/framer.md`, the frame templates and `agents/crafter.md`, and what each of those keeps or rewrites, is a choice across several documents that state how a frame is written and read.
- **Implementation, crafter:** the build rewrites agent definitions and templates over several phases, so it goes to a crafter to keep what the orchestrator holds small.
- **Review, through the review chain:** the change rewrites text every framer and crafter acts on, and a defect in it shows as frames a later run misreads, not as a failing suite.
- **Automation, yes:** under `agentic` the orchestrator writes `yes` for every item, as `skills/implement/orchestration.md` *Under agentic* states.
- **Destination, open the pull request:** nothing in the issue or the owner's words asks for the branch back.
- **Merge, the orchestrator:** the owner delegated the merge into the release branch for this milestone's run on 2026-11-30, in the batch before the first edit, and `agentic pr-merge` is on the release branch.

The base is the release branch. The version move to 0.44.0 is pull request #1713, which the owner merged into the release branch on 2026-12-01 at `2afb1ea03`, so this work item leaves the version alone.
