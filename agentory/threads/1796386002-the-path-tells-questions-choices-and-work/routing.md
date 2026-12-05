# Routing: 1796386002-the-path-tells-questions-choices-and-work

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1842-agentic-path-draws-no-questions-choices-or-work |

Answered 2026-12-04 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-04, in the one batch for the request that runs milestone `release: 0.51.1` (#1841 and #1842), and approved that number in the same batch. In the same batch the owner chose Fable as this item's framer model. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer, on Fable by the owner's answer.** The issue leaves open which records the drawing copies and where each stands, how text is escaped and cut for Mermaid, what the pull request body's section carries, and whether a drawing of questions, choices and work changes anything for its reader at all; the frame states these before the build.
- **Implementation, crafter.** The change rewrites what `agentic path` and the body's drawn section carry; the orchestrator keeps no build in its own context.
- **Review, through the review chain.** The change alters the section `agentic pr-body` writes and `chain_check.py`'s body arm composes again in every repository that installs the plugin, a format another program reads, so it is no small change by `skills/implement/orchestration.md` *A small change*.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3. The release's other work item, #1841's, changes how `pr_body.py#_check` names a missing run of lines and merges first; this item's build starts from a release branch that holds it.
