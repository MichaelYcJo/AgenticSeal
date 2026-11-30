# Routing: 1796017517-an-ended-run-keeps-the-hook-on

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Branch | fix/1672-an-ended-run-keeps-the-automation-hook-on |

Answered 2026-11-30 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-11-30, for a request naming the milestone *a run waits on a person only where its act cannot be taken back*, and in the same batch added #1672 to the milestone as a work item of its own. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the issue lists candidate facts that could tell an ended run from a live one and leaves the choice to a frame, and #1690 has since changed what the hook reads, so what of #1672 still stands is a judgment on the tree.
- **Implementation, crafter:** this session orchestrates the milestone's other work items beside this one, so the build goes to a crafter to keep what the orchestrator holds small.
- **Review, through the review chain:** the change touches `hooks/ask-under-automation.py` and `lib/routing.py`, and a defect there stops or lets through every session's question.
- **Automation, yes:** every question the orchestrator foresees has a default the tree or the framer can give.
- **Destination, open the pull request:** nothing in the issue or the batch asks for the branch back.

The base is the release branch. In the same batch the owner chose that this work item merges after #1681's, which changes the same hook, and delegated the merge into the release branch to the orchestrator under the three conditions #1682's body states.
