# Routing: 1796339288-a-version-only-pull-request-runs-no-suite

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/1822-a-version-only-pull-request-runs-the-whole-suite |

Answered 2026-12-04 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-04, in the one batch for the request that opened milestone `release: 0.50.3` (#1822, #1804, #1816, #1685, #1730 and #1598). The same batch approved the number 0.50.3. The orchestrator chose that #1822, #1804, #1816, #1685 and #1730 run side by side, since each changes files no other of them changes, and that #1598 starts once #1730 has merged; the milestone's description states that order. The version moves at the end of the release in a pull request of its own, so this item carries no move. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer.** The issue states what is skipped and where, `.github/workflows/test.yml`, and leaves open how a workflow learns that a pull request into `release/**` changes `.claude-plugin/plugin.json` alone, and how a skipped leg reads to a required check. Those are design choices, and the change moves what CI runs, a check's behaviour.
- **Implementation, crafter.** Four other work items run beside this one, so the orchestrator keeps no build in its own context.
- **Review, through the review chain.** The change alters which jobs a check runs, so it is no small change by `skills/implement/orchestration.md` *A small change*: its second judged clause fails on a workflow other programs read.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
