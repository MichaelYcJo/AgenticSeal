# Routing: 1798208714-the-release-waits-on-macos-alone

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/2160-the-release-waits-on-macos-alone |

Answered 2026-12-25 by the orchestrator, before the first edit.

## Why this way

The owner answered the issue's one question on 2026-12-25: macOS leaves the required legs at the release pull request, as recommended, and the work goes on in this milestone. The owner's standing answer of 2026-12-22 is to take the recommended batch: question 1 `agentic`, question 3 the merge into the release branch by the session.

Planning is `framer` since how the macOS result is reported without holding the release, and what `agentic pr-wait` does with a leg that waits for a runner, are open. Review is through the chain since the change moves what the gate requires before a release. Implementation is `crafter`, on the owner's correction of 2026-12-03 that a build under `agentic` goes to a crafter. This item does not move the version: a pull request of its own does. Judged against `skills/implement/agentic-route.md` *Under agentic*.
