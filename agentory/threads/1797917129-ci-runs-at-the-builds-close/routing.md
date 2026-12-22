# Routing: 1797917129-ci-runs-at-the-builds-close

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | feat/2116-ci-runs-at-the-builds-close |

Answered 2026-12-22 by the orchestrator, before the first edit.

## Why this way

The owner answered on 2026-12-22 for the milestone titled `release: 0.69.0` (#2107, #2111, #2112, #2113, #2114, #2116, #2117, #2118, #2119, #2120): `agentic`, the merge into the release branch by the orchestrator, Fable framers for #2113, #2114 and #2118 and Opus framers for the rest, and `Fast checks` left without the paste test, which this item's early CI is to catch. The work item is cut from the release branch at 23f3c6bc7. Each row below is judged against `skills/implement/agentic-route.md` *Under agentic*.

- **Planning `framer`**, Opus: the issue fixes the two facts the dispatch turns on, but leaves open how the orchestrator reads the dispatched run's result before the inspector, what a failure sends to a fix pass, and how the run's commit is tied to the inspector's target, choices several steps stand on.
- **Implementation `crafter`**, Sonnet.
- **Review `through the review chain`**: the change alters the orchestrator's steps between the build and the inspection.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer.
- **Destination `open the pull request`**: neither the issue nor the answer asks for the branch back.
