# Routing: 1796021870-a-frame-states-the-plan

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/1702-a-frame-turns-into-a-guide-to-the-code |

Answered 2026-11-30 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-11-30, for the request naming the milestone *a run waits on a person only where its act cannot be taken back*, and the same day moved #1702 into that milestone as part of the same request. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the issue gives the guide, but where it stands among `agents/framer.md`, `templates/records/sdd-design.md`, `agents/inspector.md` and the orchestrator's read of the frame at the spawn, and what each of those keeps or drops, is a choice across several documents that state how a frame is written.
- **Implementation, crafter:** this session orchestrates the milestone's other work items beside this one, so the build goes to a crafter to keep what the orchestrator holds small.
- **Review, through the review chain:** the change rewrites text every framer, inspector and orchestrator acts on, and a defect in it shows as frames a later run misreads, not as a failing suite.
- **Automation, yes:** under `agentic` the orchestrator writes `yes` for every item, as `skills/implement/orchestration.md` *Under agentic* states.
- **Destination, open the pull request:** nothing in the issue or the owner's words asks for the branch back.
- **Merge, the orchestrator:** the owner delegated the merge into the release branch for this milestone's run on 2026-11-30, in the batch before the first edit. The row was written after the build, before the first round, so that `agentic pr-merge` reads it once #1682's command has reached the release branch; `frame/plan.md` *Judgments of the run* of #1682's work item holds why.
- **Branch:** renamed from `fix/` to `feat/` before its first push, when the title's prefix became `feat:` (`frame/plan.md` *Judgments of the run*).

The base is the release branch. The owner chose that this work item merges after #1672's and #1682's, and delegated the merge into the release branch to the orchestrator under the three conditions #1682's body states.
