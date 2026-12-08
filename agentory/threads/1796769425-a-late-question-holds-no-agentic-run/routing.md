# Routing: 1796769425-a-late-question-holds-no-agentic-run

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/1905-a-late-question-holds-no-agentic-run |

Answered 2026-12-09 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-09, for every issue of the milestone titled `release: 0.54.0`. The owner approved that number on 2026-12-09, and it stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1905 leaves design choices open. Its correction of 2026-12-09 puts a guard first: under the routing answer `agentic`, after the opening batch, the orchestrator's `AskUserQuestion` is refused. The frame has to decide how the hook knows a run is under `agentic` and that the opening batch has been asked, when the orchestrating session works from a branch other than a work item's. The change also reaches a rule that more than one document states: `skills/core/SKILL.md` on asking a person, `skills/implement/orchestration.md` *Under agentic*, `skills/code-review/orchestration.md` and `docs/running/the-run.md` *The run*. In the same batch, the owner approved a framer on Fable for this item.
- **Implementation `crafter`**: the change spans `hooks/ask-under-automation.py`, its cases and several texts an agent reads, which is more than the orchestrator should build while it holds the run of six work items.
- **Review `through the review chain`**: the change alters a hook's verdict and an agent's instructions, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. This item and #1864 both change `skills/implement/orchestration.md` *Under agentic*, and this item and #1875 both change the framer's framing text, so the plans' *Overlap with the release* state the merge order. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
