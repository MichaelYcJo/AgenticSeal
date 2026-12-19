# Routing: 1797694830-preflight-refuses-record-faults

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/2042-preflight-refuses-record-faults |

Answered 2026-12-20 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-20 for #2041, #2042 and #2043, which the milestone titled `release: 0.64.0` holds. In the same batch the owner approved 0.64.0 as the release's number on 2026-12-20, read as the next minor of 0.63.3 because each of the three issues changes what an agent does, which this repository counts as `feat:` though the issues are titled `perf:`, and chose a Fable framer for all three issues. Each row below is judged against `skills/implement/agentic-route.md` *Under agentic*.

- **Planning `framer`**, Fable: the issue asks which part of two record faults a script reads exactly, as `skills/core/SKILL.md` *The rule a mechanism is kept against* allows, and leaves open which parts the preflight refuses and where the line stands between what the preflight reads and what stays the inspector's judgment. Those choices differ in the records the preflight refuses, so more than one approach meets the issue's words.
- **Implementation `crafter`**: the frame, drawn before this file's first commit, holds one phase that adds a module of its own to `agentic gate` with its cases, its wiring into the preflight and the broad run, and two operations of `## Rule changes`. The orchestrator builds #2041 at the same time, and it judges a second build beside that one more than it can hold, as the **Implementation** bullet weighs it.
- **Review `through the review chain`**, with one review: the change adds refusals to a gate a run passes before the inspector's spawn, a defect in which stops every session that runs it, and it is no refactor of wiring between modules and removes, moves or narrows no test that the orchestrator expects, as the **Review** bullet states; the reading of `frame/design.md` `## Removes` before the first round may raise it.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of `skills/implement/orchestration.md` *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone. The release's other items are #2041, framed side by side with this one because it changes the gate's failure and the inspector's wait and not the preflight's arms, and #2043, taken after both because it removes from `agents/inspector.md` what they move out of the inspector's step. The order the items merge in is the plans' *Overlap with the release*, as `skills/implement/merge-order.md` states.
