### Changed

- **CI now runs on the work item's branch before the pull request opens (#2116).** Where `Test runner` names a check, exactly one workflow file defines that job and declares `workflow_dispatch`, and `Destination` reads `open the pull request`, the orchestrator dispatches the workflow at the build's close and after each fix pass. It reads the newest run before it spawns the inspector, and a failing run goes to a repair first. Before, a failure often appeared only on the pull request, after the inspector had cleared it. A repository whose key reads `local` keeps the judgment of a platform risk. A repository that meets the conditions spends more CI minutes on each work item. `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* states the rule.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-22 | The orchestrator dispatches the named check's workflow at the build's close and after each fix pass, and reads the result before the inspector | three of six items of two releases failed CI after the inspector cleared them | #2116 |
