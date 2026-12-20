# Routing: 1797694829-failed-gate-to-orchestrator

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/2041-failed-gate-to-orchestrator |

Answered 2026-12-20 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-20 for #2041, #2042 and #2043, which the milestone titled `release: 0.64.0` holds. In the same batch the owner approved 0.64.0 as the release's number on 2026-12-20, read as the next minor of 0.63.3 because each of the three issues changes what an agent does, which this repository counts as `feat:` though the issues are titled `perf:`, and chose a Fable framer for all three issues. Each row below is judged against `skills/implement/agentic-route.md` *Under agentic*.

- **Planning `framer`**, Fable: the issue leaves open how a failed broad gate reaches the orchestrator before a verdict is written, and asks that the inspector's wait on the gate be weighed between spawning it beside the gate and spawning it once the gate has ended. The approaches differ in when the inspector runs and in what a run costs in wall time and tokens, so more than one approach meets the issue's words.
- **Implementation `the session`**: the change rewrites text that the orchestrator and the inspector read, which the orchestrator can hold beside the release's other item; where the frame, once drawn, holds a plan of more than one phase that the orchestrator judges more than it can hold, the row is raised to `crafter` as the paragraph opening **A route is raised when the work outgrows it** states.
- **Review `through the review chain`**, with one review: the change rewrites the order of the orchestrator's and the inspector's steps, which is no refactor of wiring between modules and removes, moves or narrows no test that the orchestrator expects, as the **Review** bullet states; the reading of `frame/design.md` `## Removes` before the first round may raise it.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of `skills/implement/orchestration.md` *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. The release's other items are #2042, framed side by side with this one because it changes the preflight's arms and not the gate's failure or the inspector's wait, and #2043, taken after both because it removes from `agents/inspector.md` what they move out of the inspector's step. The order the items merge in is the plans' *Overlap with the release*, as `skills/implement/merge-order.md` states.
