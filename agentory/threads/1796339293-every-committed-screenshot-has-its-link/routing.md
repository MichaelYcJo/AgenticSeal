# Routing: 1796339293-every-committed-screenshot-has-its-link

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1730-a-pull-request-opens-without-its-screenshot-links |

Answered 2026-12-04 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-04, in the one batch for the request that opened milestone `release: 0.50.3` (#1822, #1804, #1816, #1685, #1730 and #1598). The same batch approved the number 0.50.3. The orchestrator chose that #1822, #1804, #1816, #1685 and #1730 run side by side, since each changes files no other of them changes, and that #1598 starts once #1730 has merged, since #1598 rewrites lines of `tests/skills/test_chain_check.py`, which a case of this item may extend; the milestone's description states that order. The version moves at the end of the release in a pull request of its own, so this item carries no move. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer.** The issue leaves a design choice open: whether `agentic pr-body` or the chain check over the body refuses a body that links no committed screenshot. Either changes a check's verdict on a pull request in every repository that installs the plugin.
- **Implementation, crafter.** Four other work items run beside this one, so the orchestrator keeps no build in its own context.
- **Review, through the review chain.** The change moves a gate's verdict, so its second judged clause of `skills/implement/orchestration.md` *A small change* fails.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
