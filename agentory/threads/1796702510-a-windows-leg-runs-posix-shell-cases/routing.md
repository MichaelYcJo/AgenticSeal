# Routing: 1796702510-a-windows-leg-runs-posix-shell-cases

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | framer |
| Implementation | crafter |
| Automation | yes |
| Merge | the orchestrator |
| Branch | test/1880-a-windows-leg-runs-posix-shell-cases |

Answered 2026-12-08 by the orchestrator, before the first edit.

## Why this way

The owner answered question 1 with `agentic` and question 3 with `merge into the release branch` in the batch of 2026-12-08, for every issue of the milestone now titled `release: 0.53.0`. The owner approved that number on 2026-12-08, and it stands in the milestone's description. Each row below is judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning `framer`**: #1880 leaves a design choice open between two answers. One is a Windows leg that runs the cases `tests/conftest.py#posix_row_shell_or_skip` guards, through a POSIX shell the runner has. The other is a recorded reason why no leg runs them. How such a leg reaches the shell is for the frame to state. The framer runs on Opus, the default for a framer.
- **Implementation `crafter`**: the change spans `.github/workflows/test.yml` and the test harness. The orchestrator does not build it while it holds the run of seven work items.
- **Review `through the review chain`**: the change alters what the pull request's CI runs on Windows, which every later pull request's checks meet. It is not small by `skills/implement/orchestration.md` *A small change*.
- **Automation `yes`**: under `agentic` the orchestrator writes `yes` for every item.
- **Merge `the orchestrator`**: the owner's answer to question 3.
- **Destination `open the pull request`**: neither the issue nor the batch asks for the branch back.
- **Branch**: the pull request lands on the release branch, the default of *Orchestrator: how the work is routed*. It runs beside the release's other items, since it changes files no other item of the release changes. The version moves at the release in a pull request of its own, as `docs/releasing/branch-and-release.md` states, so this work item leaves the version alone.
