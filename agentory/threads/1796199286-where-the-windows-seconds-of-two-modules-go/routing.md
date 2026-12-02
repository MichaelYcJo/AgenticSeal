# Routing: 1796199286-where-the-windows-seconds-of-two-modules-go

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | perf/1605-the-slowest-windows-cases-start-almost-no-git |

Answered 2026-12-02 by the repository owner, before the first edit.

## Why this way

The owner answered question 1 of `skills/implement/routing-question.md` with `agentic` on 2026-12-02 for a request naming goal milestone 141 (#1751, then #1605), and answered question 3 with `merge into the release branch`. In the same batch the owner approved the release that holds both issues. #1751's pull request then took `feat:`, and on 2026-12-02 the owner left the choice of the number to the orchestrator, which renamed the release's milestone `release: 0.48.0`. #1751 merged into the release branch before this work item was framed. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*:

- **Planning, framer:** the issue fixes what to measure and leaves the method open: how a Windows leg yields per-case and per-phase seconds, and how the module total is split among fixture builds, copies, the cases' own work and time outside any phase. It also leaves open which reading the 60 s threshold of `CONTRIBUTING.md` *The test layout* takes, which is a rule.
- **Implementation, crafter:** the work writes a measurement, the runs that take it on the Windows leg of the work item's branch, and a reading with a recommendation for each large share. The orchestrator of this session framed, reviewed and merged #1751 first, so a builder with a context of its own holds the work.
- **Review, through the review chain:** the reading decides a rule's reading and may change the text `CONTRIBUTING.md` states, so the change is not small by *A small change*.
- **Automation, yes:** every item under `agentic` writes `yes`.
- **Merge, the orchestrator:** the owner's answer to question 3.
- **Destination, open the pull request:** nothing in the issue or the batch asks for the branch back.

The version moves at the end of the release, in a pull request of its own, so this work item carries no move. The Windows runs are a `workflow_dispatch` of the `tests` workflow on this branch, which `docs/running/the-run.md` *The run* makes the run's own, so they need no person.
