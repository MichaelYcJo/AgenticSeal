### Changed

- **The inspector starts without waiting for the CI run the orchestrator dispatched (#2156).** The orchestrator reads that run's state before its runs on the real path and again before the commit that precedes the preflight, without waiting. The pull request opens once the run has passed and the inspector has cleared the work, in whichever order the two come. The opening is not held on a run that was never dispatched or cannot be read, nor on a job that again gets no runner.
  - A failure for a defect of the work opens no pull request, whatever the verdict. A failure read while the inspector works does not stop it, and the repair waits for its hand-back.
  - A row of `gaps.md` that only the pull request checks or the broad run answers stays open into the pull request where no passed run covered the code at the preflight's commit. Where the run passes later, the cases it skipped are looked for once, before the pull request opens.
  - Where `Test runner` reads `local` and the work's risk is platform-specific, neither the broad run nor the spawn waits on the dispatched run, and the opening does.
  - On an open pull request, too, no spawn waits on a run, and `agentic pr-wait` reads the checks once the verdict is `cleared`.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-25 | The wait on the dispatched CI run moves from each spawn of the inspector to the opening of the pull request | the inspector reads the branch's tree and needs no result of the run, so the wait held only the start of its work | https://github.com/MichaelYcJo/AgenticSeal/issues/2156 |
| 2026-12-25 | A row the run has not answered by the preflight's commit stays open into the pull request | a commit of `gaps.md` after the verdict would lapse it, and `agentic pr-wait` reads the answer | https://github.com/MichaelYcJo/AgenticSeal/issues/2156 |
