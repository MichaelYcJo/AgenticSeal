# Routing: 1798422271-an-inspection-starts-while-only-the-owner-can-answer

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/2191-an-inspection-starts-while-only-the-owner-can-answer |

Answered 2026-12-28 by the orchestrator, before the first edit.

## Why this way

The orchestrator proposed on 2026-12-28 to run the milestone under question 1 `agentic`, with question 3 answered as the merge into the release branch by the session and the merge of the release pull request by the owner. The owner answered yes and asked to wait, and told the session to start later on the same day.

Planning is `framer` since #2191 leaves open how the orchestrator tells a reason only the owner can answer from one it can repair, and where the answer is written so that the inspector reads it. Review is through the chain since the change alters when an inspection starts. Implementation is `crafter`, so that the party that reads the frame is not the one that builds it. The base is the release branch. This item does not move the version. It runs in a worktree of its own, beside the work items of #2189 with #2190, which merges first, and of #2192, which merges after it. Judged against `skills/implement/agentic-route.md` *Under agentic*.
