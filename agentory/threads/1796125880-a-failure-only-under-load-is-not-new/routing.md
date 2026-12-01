# Routing: 1796125880-a-failure-only-under-load-is-not-new

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1716-a-failure-only-under-load-is-not-new |

Answered 2026-12-01 by the orchestrator, before the first edit.

## Why this way

On 2026-12-01 the owner set the order of the next milestones and asked this session to take milestone *a broad run fails only for what the change broke*, which holds #1716 alone. In the batch asked before the first edit, the owner answered question 1 of `skills/implement/routing-question.md` with `agentic` and question 3 with *merge into the release branch*. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** #1716 leaves the design open. It names options for how the gate tells a failure the change caused from one that does not hold from run to run, and asks the frame to state what evidence lets the gate say a failure is not this work's. The work also rewrites a rule that more than one document states: *The broad gate* and *Three returns and stop* of `skills/verify/orchestration.md`, and the gate's report.
- **Implementation, crafter:** the build changes the broad gate's command, its report and `trail/gate.md`, with their tests, and the texts that state the gate's reading.
- **Review, through the review chain:** the change alters a gate's verdict. A defect there would either send unrelated work back or let a failure the change caused through, in every repository that runs the gate.
- **Automation, yes:** under `agentic` the orchestrator writes `yes` for every item.
- **Destination, open the pull request:** nothing asks for the branch back.
- **Merge, the orchestrator:** the owner's answer to question 3, written as given. The merge into the default branch stays the owner's.

#1716 is a `fix:`. The pull request goes into the release branch, and the version moves at the release (`CONTRIBUTING.md`).
