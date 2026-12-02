# Routing: 1796171341-every-workflow-command-is-escaped

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1740-workflow-commands-print-values-raw |

Answered 2026-12-02 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-12-02, for a request naming #1769 and the next milestones, 136 *the gate and the check report what failed, in lines nothing can forge* (#1739, #1740) and 137 *a work item with no round is timed like one with rounds* (#1710), and answered question 3 with `merge into the release branch`. In the same batch the owner approved the release's number 0.47.0 and the opening of the milestone `release: 0.47.0` that holds the four issues. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer:** the issue leaves open whether each writer escapes as `lib/console.py#annotate` does or prints through it, and the scripts under `.github/scripts/` may not import `lib/`; the class of writers is to be listed whole (contract rule 12), beyond the four the issue names.
- **Implementation, crafter:** this session orchestrates the release's four work items side by side, so the build goes to a crafter to keep what the orchestrator holds small.
- **Review, through the review chain:** the issue names four writers in four files, so the change is not small by *A small change*.
- **Automation, yes:** every item under `agentic` writes `yes`.
- **Merge, the orchestrator:** the owner's answer to question 3.
- **Destination, open the pull request:** nothing in the issue or the batch asks for the branch back.

The release's other work items are #1769, #1739 and #1710. The version moves at the end of the release, in a pull request of its own, as the owner's batch answer asked, so no work item of the release carries the move.
