# Routing: 1796312028-the-core-cap-holds-at-real-plugin-roots

| Axis | Answer |
|---|---|
| Review | straight to the PR |
| Destination | open the pull request |
| Planning | the session |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1813-the-core-cap-holds-at-real-plugin-roots |

Answered 2026-12-04 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` ("마일스톤 0.50.2 agentic으로 병렬진행하자") and question 3 with `merge into the release branch` on 2026-12-04, in the one batch for the request that names milestone 149 (#1813, #1814 and #1772's later parts). The same batch chose that #1813, #1814 and #1772's part on `skills/implement/` run side by side, and that #1772's two other parts start once that part has merged. The release's number was approved before this run and stands in the milestone. The version moves at the end of the release in a pull request of its own, so this item carries no move. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, the session.** The issue fixes the change at its coordinates, `lib/core.py#ROOT_ROOM` and the case of `tests/lib/test_core.py` that reads it, and leaves one choice, the length, which the session draws from the measured roots. The change moves the length at which a case refuses, a check's verdict, so it takes a frame by `skills/implement/orchestration.md` *Orchestrator: when a work item is required*.
- **Implementation, the session.** The diff is one constant and its comment, which threatens nothing the orchestrator has to hold.
- **Review, straight to the PR.** The change is small by `skills/implement/orchestration.md` *A small change*: one file outside the tests, well under 50 lines; the case fails at the new length on a core grown past the cap; and no format another program reads changes. Read at `58ba5c799` with `lib/core.py#whole`, the root enters the output once, so the output grows by one character for each character of root, and at a root of 200 characters the tree's core gives 9,648 characters, 352 under the cap, so no cut of the core is expected.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
