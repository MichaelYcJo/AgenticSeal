# Routing: 1797553874-a-graph-index-narrows-the-reading

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/1554-a-graph-index-narrows-the-reading |

Answered 2026-12-18 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-18 for the milestone titled `release: 0.64.0`, which holds #1554 and the settle of the work items released from 0.61.1 to 0.63.1. In the same batch the owner answered that the run's result decides the version: 0.64.0 where the agent definitions change, 0.63.2 where the tree is left unchanged. The paid run itself was approved in the batch of 2026-12-15 for the milestone titled `release: 0.61.0`, as the issue's body records. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**, Opus: the issue fixes the two results its *Done when* accepts, but it leaves open how the side with the index is built: where code-review-graph is installed and its index built, whether the side reads it through the MCP tools or the read-only CLI, and which cases and runs the two sides pair over. Those choices differ in what the run reads and in whether `compare` pairs the two sides, so more than one approach meets the issue's words.
- **Implementation `the session`**: the build is expected to be one phase that sets up the indexed side and takes the paid run, and, where the run shows a saving with no lost finding, one sentence each in the proofer's and the framer's definitions. The orchestrator holds that beside the run, as the **Implementation** bullet weighs it. Where the frame holds more than one phase that the orchestrator judges more than it can hold, the route is raised to `crafter`.
- **Review `through the review chain`**: where the run shows a saving, the change edits two agent definitions, text an agent reads, and no case fails with that sentence taken out, so the first judged clause of *A small change* does not hold. The item takes one review; where the frame's `## Removes` removes, moves or narrows an existing test, it keeps the default of three, as the paragraph opening **A route is raised when the work outgrows it** states.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. The settle is no work item and lands on the release branch in a pull request of its own.
