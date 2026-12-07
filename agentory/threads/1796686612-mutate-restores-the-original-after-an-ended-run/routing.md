# Routing: 1796686612-mutate-restores-the-original-after-an-ended-run

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1863-mutate-restores-the-original-after-an-ended-run |

Answered 2026-12-08 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-08, for every issue of the milestone `release: 0.51.6`; the release number was approved by the owner on 2026-12-08 and stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1863's *Done when* leaves a design choice open, whether a start that finds a copy left by an ended run restores it or names the file and refuses to start, and where the copy stands beside the run's own output.
- **Implementation `crafter`**: the change spans `agentic mutate`'s exit paths, its start and their cases, too large for the orchestrator to build while it holds the run of five work items.
- **Review `through the review chain`**: the change adds a file another run of the command reads at its start, a format another program reads, so it is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. The work item runs beside the release's other work items; the milestone's description orders #1867 first because it changes how a fix pass writes its close blocks, and that order binds the merge, not the frame or the build, since a spawned agent reads the installed plugin's copy of the fix pass's texts. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
