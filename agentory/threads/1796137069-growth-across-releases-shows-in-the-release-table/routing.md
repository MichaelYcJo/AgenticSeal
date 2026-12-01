# Routing: 1796137069-growth-across-releases-shows-in-the-release-table

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1749-growth-across-releases-shows-in-the-release-table |

Answered 2026-12-01 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-01, in the one batch for milestone 138 (#1747, #1749, #1748). The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer.** The issue leaves the second reference point open between a fixed older tag and the tag the newest `flow-baseline` comment measured, and the table is stated in more than one document (`CONTRIBUTING.md`, `docs/releasing/release-checklist.md`, `evals/README.md`), so a design choice stands open.
- **Implementation, crafter.** The build changes `.github/scripts/release_report.py`, the workflow step that runs it and `tests/github/test_release_report.py`, and the orchestrator holds two other work items of the milestone at the same time.
- **Review, through the review chain.** The change is not small by `skills/implement/orchestration.md` *A small change*: it changes more than one file outside its tests, and it changes the table a person reads before a merge.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
