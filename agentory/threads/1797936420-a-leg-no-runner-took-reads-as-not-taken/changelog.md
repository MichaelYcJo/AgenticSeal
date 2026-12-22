### Fixed

- **A CI job that no hosted runner took is told apart from a failed one without opening a log (#2135).** When a dispatched run fails, the orchestrator first lists the run's jobs that neither succeeded nor were skipped. A job that was cancelled with runner number 0 and no steps was taken by no runner. It goes to no fix pass and counts as no return of the broad gate. Where every listed job is such a job or needed one, the orchestrator reruns the failed jobs once and waits again. At a second time it names the job in its report and no longer holds the inspector on it. For a cancelled check at the pull request, it reads the check's run the same way, takes a check that failed only because it needed that job as part of the same state, and at a second time it does not treat the pull request as checked.
- This repository's `broad gate` job now prints such a job as `abandoned (not taken: no runner took at least one of its jobs)`, and stays red. A rerun of the failed jobs answers it.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | On a failed dispatched run, or a cancelled check at the pull request, the orchestrator reads the run's jobs before any log, and reruns once for a job no runner took | the orchestrator was told such a job names no defect and had no way to tell one without a log | https://github.com/MichaelYcJo/AgenticSeal/issues/2135 |
