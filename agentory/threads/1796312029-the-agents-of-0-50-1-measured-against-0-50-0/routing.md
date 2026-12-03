# Routing: 1796312029-the-agents-of-0-50-1-measured-against-0-50-0

| Axis | Answer |
|---|---|
| Review | straight to the PR |
| Destination | open the pull request |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | test/1814-the-agents-of-0.50.1-measured-against-0.50.0 |

Answered 2026-12-04 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` ("마일스톤 0.50.2 agentic으로 병렬진행하자") and question 3 with `merge into the release branch` on 2026-12-04, in the one batch for the request that names milestone 149 (#1813, #1814 and #1772's later parts). The same batch chose that #1813, #1814 and #1772's part on `skills/implement/` run side by side, and fixed the measurement: both sides run on Sonnet 5.5 with `--runs 2` and `--max-cost-usd 45`, and a side the ceiling cuts short is recorded and the comparison goes on; the issue body carries those answers. The version moves at the end of the release in a pull request of its own, so this item carries no move. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, no row.** The work is a measurement and its report: it alters no gate, hook, skill or agent text, so `skills/implement/orchestration.md` *Orchestrator: when a work item is required* asks for the closing memo and no frame. A grader that fails because of a moved rule gets an issue or a fix in another work item of the release, as the issue's *Done when* states.
- **Implementation, the session.** The session runs `evals/scripts/noninferiority.py` and reads its records; no diff outside the work item's records is expected.
- **Review, straight to the PR.** The diff is the work item's records, which the inspector reads; no source changes.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
