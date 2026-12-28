# Routing: 1798421236-a-long-wait-loses-the-agents-cache

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/2192-a-long-wait-loses-the-agents-cache |

Answered 2026-12-28 by the orchestrator, before the first edit.

## Why this way

The orchestrator proposed on 2026-12-28 to run the milestone under question 1 `agentic`, with question 3 answered as the merge into the release branch by the session and the merge of the release pull request by the owner. The owner answered yes and asked to wait, and told the session to start later on the same day.

Planning is `framer` since #2192 leaves two choices open: how an agent that waits on its own command keeps its cache, and whether an agent that handed back is resumed or spawned fresh. Review is through the chain since the change alters what every agent does while it waits. Implementation is `crafter`, so that the party that reads the frame is not the one that builds it. The base is the release branch. This item does not move the version. It is framed beside the work item of #2189 and #2190, in a worktree of its own. Judged against `skills/implement/agentic-route.md` *Under agentic*.
