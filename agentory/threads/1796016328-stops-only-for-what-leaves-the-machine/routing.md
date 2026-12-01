# Routing: 1796016328-stops-only-for-what-leaves-the-machine

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Branch | feat/1681-1675-a-run-stops-only-for-what-leaves-the-machine |

Answered 2026-11-30 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-11-30, for a request naming the milestone *a run waits on a person only where its act cannot be taken back*, and in the same batch added #1675 to this work item and #1672 to the milestone as a work item of its own. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the issue leaves three design choices to the frame: what the Automation axis, the box under `manual` and the hook's `No default:` exit keep once no decision about the branch's content stops a run, and the work rewrites a rule that `docs/running/the-run.md`, the orchestration document, the routing question and both READMEs state.
- **Implementation, crafter:** the diff spans a hook, its tests and several documents, and this session orchestrates the milestone's other work items beside it, so the build goes to a crafter to keep what the orchestrator holds small.
- **Review, through the review chain:** the change touches `hooks/ask-under-automation.py`, and a defect there stops or lets through every session's question, and it rewrites text the orchestrator acts on in every run.
- **Automation, yes:** under `agentic` the orchestrator writes `yes` for every item, as `skills/implement/orchestration.md` *Under agentic* states.
- **Destination, open the pull request:** nothing in the issue or the batch asks for the branch back.

The base is the release branch. In the same batch the owner delegated the merge into the release branch to the orchestrator, under the three conditions #1682's body states, and chose that this work item merges before the milestone's other two; `frame/plan.md` *Overlap with the release* states the order.
