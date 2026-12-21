# Routing: 1797829130-a-should-is-deferred-unless-small

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/2068-a-should-is-deferred-unless-small |

Answered 2026-12-21 by the orchestrator, before the first edit.

## Why this way

The owner answered the batch of 2026-12-21 for #2065, #2066, #2067 and #2068, which the milestone titled `release: 0.66.0` holds, with "ㅇㅇ 진행해": the route `agentic`, the merge into the release branch by the orchestrator, framers on Opus, and 0.66.0 as the release's number because each of the four issues changes what an agent does or reads, which this repository counts as `feat:`. #2065 and #2066 have merged into the release branch, and this work item is cut from it. On 2026-12-21 the owner asked that this item run beside #2067 rather than after it ("병렬로진행가능하잖아"), so it is built in a worktree of its own while #2067 is framed in the main clone. Each row below is judged against `skills/implement/agentic-route.md` *Under agentic*.

- **Planning `framer`**, Opus: the issue leaves open where a `should` is deferred by default, which text decides that a fix is small, and what the proofer and the orchestrator read at a round's end. The approaches differ in which rounds run and in what a check refuses.
- **Implementation `crafter`**: the change is to the rules of the rounds and the close of a finding across the orchestrator's, the proofer's and the fix pass's texts, with the checks that read a close, which the orchestrator judges more than it can hold beside a second work item.
- **Review `through the review chain`**, with the default of three: the change narrows when a fix pass and a round run, and removes the rules and cases that hold the old ones.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer in the batch.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of `skills/implement/orchestration.md` *Orchestrator: how the work is routed*. The version moves at the release in a pull request of its own. #2067 runs beside this item; the two items merge in the order their plans' *Overlap with the release* gives, as `skills/implement/merge-order.md` states.

The issue's *Done when* 2 is a reading taken after the release, and the run does not deliver it: it is a leftover for the owner's next measurement, as the issue states.
