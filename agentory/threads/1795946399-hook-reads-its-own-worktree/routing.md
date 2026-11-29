# Routing: 1795946399-hook-reads-its-own-worktree

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | the session |
| Implementation | the session |
| Automation | yes |
| Branch | fix/1690-hook-reads-its-own-worktree |

Answered 2026-11-29 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-11-29 for #1688 and #1689, and the same day filed #1690 and asked for it in the same request, so the orchestrator chose each row under `skills/implement/orchestration.md` *Under agentic*. The change touches a hook, `hooks/ask-under-automation.py`, and the reader it calls, `lib/routing.py#open_declarations`, and a defect there stops or lets through every session's question, so it takes a work item and the review chain. The issue fixes the change at its coordinate, the worktree the payload's `cwd` stands in, so the session plans it with no frame from a framer, and the diff is small enough for the session to build. Every question the orchestrator foresees has a default the tree gives, so `Automation` reads `yes`.

The base is the release branch of the patch milestone `release: 0.42.1`, cut from `main` on 2026-11-29 for this request, since a hook firing where it should not does not wait for other changes (`skills/implement/orchestration.md`, the paragraph opening **Which branch the pull request lands on**). The release holds two other work items of this request, #1689 and #1688; this one carries the version move (`skills/implement/merge-order.md`), and `frame/plan.md` *Overlap with the release* states the order they merge in.
