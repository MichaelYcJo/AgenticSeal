### Changed

- **The release pull request of this repository passes without waiting for the macOS test leg (#2160).** macOS still runs beside the other legs, in a job of its own, `pytest-macos`, and neither the required `broad gate` check nor the release table waits for it. A release could have to wait for GitHub to give the leg a runner, and `broad gate` failed when it got none. The release checklist now waits on the required checks alone, and has the orchestrator read the macOS leg before the hand-over and, where it had not passed, after the merge. So a defect that only macOS shows can reach a release with no check holding it back.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-25 | `broad gate` no longer judges the macOS leg. The release pull request is waited on by its required checks, not with `agentic pr-wait`, and the orchestrator reads the macOS leg and tells the owner its state before the merge, and reads a leg that had not passed again after it | the release waited for a macOS runner, and in the runs the issue counts macOS caught no failure the other legs missed | https://github.com/MichaelYcJo/AgenticSeal/issues/2160 |
