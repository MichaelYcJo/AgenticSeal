# Routing: 1796223381-test-records-cases-in-process

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/1792-test-records-cases-in-process |

Answered 2026-12-02 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-02, in the one batch for the release that holds #1786, #1787 and #1792. The same batch let the run dispatch the `tests` workflow (`workflow_dispatch`) and download its `test-durations` artifact for this issue's Windows readings, before and after the change; the issue body carries that answer. Before the batch, on 2026-12-02, the owner and the orchestrator agreed in conversation that this work item's crafter runs on Sonnet 5.5, since the change is to test code and its result reads as numbers; the orchestrator spawns every crafter of this work item with that model, and every other party on its definition's model. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, framer.** The issue fixes the two steps, and leaves open how the first step's three-part timing is taken on the Windows leg (`GIT_TRACE2_PERF` or a `git` shim, and what a dispatched run carries to print it) and which of the 19 cases keep running the check as a process. A crafter builds only against a frame.
- **Implementation, crafter.** The build rewrites cases of `tests/skills/test_chain_check.py`, a module the orchestrator does not hold while it runs the release.
- **Review, through the review chain.** The change touches a test module of more than 50 lines and decides which cases keep the process boundary, which a reader of the diff weighs; it is not small by `skills/implement/orchestration.md` *A small change*.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
- **Order.** This work item follows #1786 and #1787, both merged into the release branch before this one was branched. The version moves at the end of the release in a pull request of its own, so this work item carries no move. A dispatched `tests` run needs a pushed branch, so the orchestrator pushes this branch for each Windows reading the frame asks for; agents push nothing (contract rule 6).
