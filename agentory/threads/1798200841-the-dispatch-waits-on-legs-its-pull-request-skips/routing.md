# Routing: 1798200841-the-dispatch-waits-on-legs-its-pull-request-skips

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/2154-the-dispatch-waits-on-legs-its-pull-request-skips |

Answered 2026-12-25 by the orchestrator, before the first edit.

## Why this way

The owner asked on 2026-12-25 for an audit of the whole project, for its proposals to be filed as issues and for the milestone that holds them to be run. The owner's standing answer of 2026-12-22 is to take the recommended batch: question 1 `agentic`, question 3 the merge into the release branch by the session.

Planning is `framer` since how a dispatch asks for the two legs, and how the gate tells that skip from another, are open and differ in what the gate lets through. Review is through the chain since the change alters what the broad gate accepts. Implementation is `crafter`, on the owner's correction of 2026-12-03 that a build under `agentic` goes to a crafter even where it is small, and since work items run side by side. This item does not move the version: a pull request of its own does. Judged against `skills/implement/agentic-route.md` *Under agentic*.
